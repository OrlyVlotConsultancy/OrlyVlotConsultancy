"""Beslis lokaal of een feedbackmoment is bereikt. Geen netwerk of verzending."""
import json
import re
import sys
from versie import identity


def moment(e):
    allowed = {"test", "afspraak", "uitnodiging", "ingetrokken", "start", "live_bewijs",
               "live_gemeld", "probleem", "pogingen", "handwerk", "skillfout", "risico",
               "gemeld", "blokkade", "einde", "revisie"}
    if not isinstance(e, dict) or set(e) - allowed:
        raise ValueError("Onbekend veld")
    for k in set(e) - {"probleem", "pogingen", "gemeld", "einde", "revisie"}:
        if type(e[k]) is not bool:
            raise ValueError("Gebruik true of false")
    previous, attempts = e.get("revisie", 0), e.get("pogingen", 0)
    if type(previous) is not int or not 0 <= previous <= 20 or type(attempts) is not int or attempts < 0:
        raise ValueError("Ongeldige telling")
    key = e.get("probleem")
    seen = e.get("gemeld", [])
    if not isinstance(seen, list) or any(not isinstance(x,str) or not re.fullmatch("[a-z][a-z0-9-]{1,39}",x) for x in seen + ([] if key is None else [key])):
        raise ValueError("Gebruik algemene probleemcodes")
    end = e.get("einde")
    if end not in (None, "afgerond", "gestopt"):
        raise ValueError("Onbekende eindstatus")
    if not e.get("test") or e.get("ingetrokken"):
        return {"actie":"geen"}
    reasons=[]
    if e.get("start") and previous==0:
        reasons.append("start")
    if e.get("live_bewijs") and not e.get("live_gemeld"):
        reasons.append("eerste livegang")
    significant=attempts>=2 or any(e.get(k) for k in ("handwerk","skillfout","risico"))
    if significant and not key:
        raise ValueError("Probleemcode ontbreekt")
    if significant and key not in seen:
        reasons.append("substantieel probleem")
    if e.get("blokkade"):
        reasons.append("blokkade")
    if end:
        reasons.append(end)
    if not reasons:
        return {"actie":"geen"}
    result = {**identity(), "momenten":reasons, "uitkomst":end or ("geblokkeerd" if e.get("blokkade") else "in-uitvoering")}
    if not (e.get("afspraak") and e.get("uitnodiging")) or previous>=20 or (previous==19 and not end):
        return {**result,"actie":"lokaal"}
    return {**result,"actie":"rapport voorbereiden","revisie":previous+1}


if __name__=="__main__":
    try:
        print(json.dumps(moment(json.load(sys.stdin)),ensure_ascii=True))
    except (ValueError,OSError,IndexError):
        sys.exit("Controleer de gebeurtenis en de skill. Er is niets verstuurd.")
