"""Lokale proef zonder netwerk, echte adressen of verzending. Python 3.9+."""
import argparse
import json
from pathlib import Path
import re
import sqlite3

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def config(path):
    def unique(pairs):
        out = dict(pairs)
        if len(out) != len(pairs):
            raise ValueError("Dubbele JSON-sleutel")
        return out
    return json.loads(Path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=unique)


def check(data, origin):
    schema = config(ASSETS / "opt-in.schema.json")
    props = schema["properties"]
    if not isinstance(data, dict) or set(data) - set(props):
        raise ValueError("Onbekend veld of onjuist object")
    required = set(schema["required"])
    for rule in schema["allOf"]:
        condition = rule["if"]["properties"]["state"]
        if data.get("state") in condition.get("enum", [condition.get("const")]):
            required.update(rule["then"]["required"])
    if required - set(data):
        raise ValueError("Ontbreekt: " + ", ".join(sorted(required - set(data))))
    for key, value in data.items():
        field = props[key]
        if "const" in field:
            ok = type(value) is int and value == field["const"]
        else:
            ok = (isinstance(value, str) and value.strip()
                  and len(value) <= field.get("maxLength", 512)
                  and ("enum" not in field or value in field["enum"])
                  and ("pattern" not in field or re.fullmatch(field["pattern"], value)))
        if not ok:
            raise ValueError("Ongeldig veld: " + key)
    if data["siteOrigin"] != origin:
        raise ValueError("Doelhost wijkt af")
    return data["state"]


def test_contract():
    demo = config(ASSETS / "opt-in.json")
    origin = demo["siteOrigin"]
    ready = dict(demo, state="ready", testEvidenceRef="offline")
    live = dict(ready, state="live", publishEvidenceRef="offline")
    for d in (demo, ready, live, dict(demo, state="paused")):
        check(d, origin)
    for d in (dict(demo, state="ready"), dict(ready, state="live"),
              dict(demo, email="a@example.invalid"), dict(live, submitPath="//example.org"),
              dict(live, siteOrigin="https://anders.example"), dict(demo, contractVersion=True)):
        try:
            check(d, origin)
        except ValueError:
            continue
        raise RuntimeError("Ongeldige overdracht aanvaard")


def test_db():
    db = sqlite3.connect(":memory:")
    run = db.execute
    run("PRAGMA foreign_keys=ON")
    db.executescript((ASSETS / "start.sql").read_text(encoding="utf-8"))
    def expect(*ids):
        actual = {row[0] for row in run("SELECT id FROM eligible")}
        if actual != set(ids):
            raise RuntimeError(f"Verwacht {ids}, kreeg {actual}")
    def denied(sql):
        try:
            run(sql)
        except sqlite3.IntegrityError:
            return
        raise RuntimeError("Dubbele of ongeldige invoer geaccepteerd")
    run("INSERT INTO contact VALUES ('a','a','a@example.invalid',NULL)")
    run("INSERT INTO contact VALUES ('b','b','b@example.invalid',NULL)")
    run("INSERT INTO event VALUES ('req','a','form','abc','requested','gids',1)")
    denied("INSERT INTO event VALUES ('req2','a','form','abc','requested','gids',1)")
    run("INSERT INTO job(id,contact_id,logical_key,kind,event_id,content_version,due) VALUES('d','a','gids-abc','delivery','req','v1',1)")
    expect()
    run("UPDATE job SET state='queued'")
    expect("d")
    denied("INSERT INTO job(id,contact_id,logical_key,kind,event_id,content_version,due) VALUES('d2','a','gids-abc','delivery','req','v2',1)")
    denied("INSERT INTO job(id,contact_id,logical_key,kind,event_id,content_version,due) VALUES('x','b','x','delivery','req','v1',1)")
    def permission(key, purpose, decision, at):
        run("INSERT INTO permission VALUES(NULL,?,'a',?,?,'form','v1',?,NULL)", (key,purpose,decision,at))
    permission("n","news","allow",1)
    run("INSERT INTO job VALUES('n','a','editie','newsletter',NULL,NULL,'n','news','v1',1,'queued')")
    expect("d","n")
    permission("stop","news","deny",3)
    permission("old","news","allow",2)
    expect("d")
    permission("again","news","allow",4)
    expect("d")
    permission("s","nurture","allow",2)
    run("INSERT INTO enrollment VALUES('e','a','serie','v1','active','workshop')")
    run("INSERT INTO job VALUES('s','a','stap1','series',NULL,'e','s','nurture','v1',1,'queued')")
    expect("d","s")
    run("UPDATE enrollment SET state='paused'")
    expect("d")
    run("UPDATE enrollment SET state='active'")
    run("INSERT INTO suppression VALUES('a','marketing','afmelding',5)")
    expect("d")
    run("DELETE FROM suppression")
    run("INSERT INTO event VALUES('p','a','shop','order1','paid','workshop',6)")
    run("INSERT INTO job VALUES('o','a','order1','order','p',NULL,NULL,NULL,'v1',1,'queued')")
    expect("d","o")
    # Dezelfde koopstop geldt voor een losse nieuwsbrief die de workshop promoot.
    run("UPDATE job SET proof_id='again' WHERE id='n'")
    expect("d","o","n")
    run("INSERT INTO job_offer VALUES('n','workshop')")
    expect("d","o")
    # Dezelfde claim als in de werkwijzer. Een tweede planner krijgt geen rij.
    if sqlite3.sqlite_version_info >= (3, 35, 0):
        claim = "UPDATE job SET state='sending' WHERE id=? AND id IN (SELECT id FROM eligible) RETURNING id"
        if run(claim, ("d",)).fetchall() != [("d",)] or run(claim, ("d",)).fetchall():
            raise RuntimeError("Onjuiste claim bij tweede planner")
        run("UPDATE job SET state='queued' WHERE id='d'")
    else:
        print("Claimtest overgeslagen: daarvoor is SQLite 3.35+ nodig.")
    run("INSERT INTO attempt VALUES('x','d',7,'test',NULL,'unknown')")
    expect("o")
    run("INSERT INTO suppression VALUES('a','all','bounce',8)")
    expect()
    db.close()


def test_marketing():
    from marketing import tag, plan, group
    from dashboard import build
    page="https://winkel.example/koffie"
    cfg=dict(landing=page,source="studio-mokka",campaign="gids",step="mail-01",variant="b",link="knop")
    url=tag(page+"?taal=nl#boeking",**cfg)
    if url!=page+"?taal=nl&utm_source=studio-mokka&utm_medium=email&utm_campaign=gids&utm_content=mail-01_b_knop#boeking" or tag(url,**cfg)!=url:
        raise RuntimeError("Tagging of ontdubbeling mislukt")
    for bad in [page+"?token=abc",page+"?utm_medium=ads","https://anders.example/koffie",page+"/afmelden"]:
        try:
            tag(bad,**cfg)
        except ValueError:
            continue
        raise RuntimeError("Onveilige of tegenstrijdige link getagd")
    if plan(199,.30,.40)["voorstellen"] or plan(200,.30,.40)!={"voorstellen":True,"per_variant":356,"totaal":712}:
        raise RuntimeError("Controleer drempel of steekproef")
    def groups():
        return [group(b"fictieve-testsleutel","gids",str(i)) for i in range(500)]
    if set(groups())!={"a","b"} or groups()!=groups():
        raise RuntimeError("Toewijzing niet stabiel")
    data=config(ASSETS/"voorbeeld.json")
    data["brand"]="</script><script>onveilig()</script>"
    step=data["reports"][0]["steps"][0]
    step["variants"]=step["variants"][:1]
    row=step["variants"][0]
    row["opens"]=row["open_n"]=None
    if "<script>onveilig()" in build(data):
        raise RuntimeError("Onveilige invoer")
    row["opens"]=5
    try:
        build(data)
    except ValueError:
        return
    raise RuntimeError("Ontbrekende noemer geaccepteerd")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("handoff", type=Path, nargs="?")
    parser.add_argument("--origin")
    args = parser.parse_args()
    try:
        if args.handoff:
            if not args.origin:
                parser.error("Geef de bevestigde website op met --origin")
            state = check(config(args.handoff), args.origin)
            print(f"Vorm en host akkoord ({state}). Bewijs en vrijgave niet gecontroleerd.")
        elif args.origin:
            parser.error("Geef het overdrachtsbestand mee")
        else:
            test_contract()
            test_db()
            test_marketing()
            print("Offline proef geslaagd: websitecontract, SQL-selecties, UTM, A/B en dashboard.")
    except (OSError, ValueError, sqlite3.Error) as exc:
        parser.error(str(exc))
