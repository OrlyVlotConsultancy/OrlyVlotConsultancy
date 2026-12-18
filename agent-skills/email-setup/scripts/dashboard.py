"""Maak één onafhankelijk HTML-rapport uit geaggregeerde gegevens."""
import argparse
import json
import math
from pathlib import Path
import re
from marketing import code

ROOT=Path(__file__).resolve().parents[1]


def only(obj, required):
    if not isinstance(obj,dict) or set(obj)!=set(required.split()):
        raise ValueError("Controleer velden volgens assets/voorbeeld.json")
    for key,value in obj.items():
        if key in {"brand","as_of","source","title","type","period","window","test","goal","advice","name"} and not isinstance(value,str):
            raise ValueError("Tekstveld verwacht")
        if key in {"brand","as_of","source","title","type","period","window","test","goal","advice","name"} and len(value)>600:
            raise ValueError("Label te lang")
        if isinstance(value,str) and (not value.strip() or len(value)>600 or "@" in value or "://" in value):
            raise ValueError("Kies korte neutrale labels zonder adressen of links")


def check(n,limit=None):
    if n is not None and (type(n) is not int or n<0 or (limit is not None and n>limit)):
        raise ValueError("Controleer aantal en noemer")


def items(rows):
    if not isinstance(rows,list) or not rows:
        raise ValueError("Verwacht een niet-lege lijst")
    return rows


def validate(data):
    only(data,"brand primary accent as_of source demo reports")
    if type(data["demo"]) is not bool:
        raise ValueError("Markeer fictieve gegevens met demo=true")
    for c in ["primary","accent"]:
        if not re.fullmatch("#[0-9a-fA-F]{6}",data[c]):
            raise ValueError("Gebruik zescijferige hexkleuren")
    for report in items(data["reports"]):
        only(report,"title type period window campaign steps summary")
        total=report["summary"]
        if total is not None:
            only(total,"people buyers revenue window")
            check(total["people"])
            check(total["buyers"],total["people"])
            if not total["people"] or not isinstance(total["window"],str):
                raise ValueError("Controleer aantal en meetvenster van de hele groep")
            value=total["revenue"]
            if value is not None and (type(value) not in (int,float) or not math.isfinite(value) or value<0):
                raise ValueError("Vul geldige omzet of null in")
        code(report["campaign"])
        for step in items(report["steps"]):
            only(step,"title test goal minimum advice variants")
            if step["goal"] not in ("opens","clicks","buyers") or len(items(step["variants"]))>2:
                raise ValueError("Gebruik één of twee groepen en een bekend meetdoel")
            check(step["minimum"])
            if step["minimum"]==0:
                raise ValueError("Gebruik null bij onbekende steekproef")
            for row in step["variants"]:
                only(row,"name sent delivered open_n opens click_n clicks visits buyer_n buyers revenue unsubs")
                if row["sent"] is None:
                    raise ValueError("Aantal verzonden berichten ontbreekt")
                check(row["sent"])
                check(row["delivered"],row["sent"])
                check(row["unsubs"],row["sent"])
                check(row["visits"])
                for key,base in (("opens","open_n"),("clicks","click_n"),("buyers","buyer_n")):
                    check(row[base],row["sent"])
                    if key!="buyers" and row[base] is not None and (row["delivered"] is None or row[base]>row["delivered"]):
                        raise ValueError("Controleer meetdekking t.o.v. serveracceptaties")
                    if row[key] is not None and row[base] is None:
                        raise ValueError("Ontbrekende noemer")
                    check(row[key],row[base])
                eur=row["revenue"]
                if eur is not None and (type(eur) not in (int,float) or not math.isfinite(eur) or eur<0):
                    raise ValueError("Gebruik niet-negatieve omzet in euro of null")


def build(data):
    validate(data)
    html=(ROOT/"assets/dashboard.html").read_text(encoding="utf-8")
    safe=json.dumps(data,ensure_ascii=True,allow_nan=False).replace("<",r"\u003c")
    return html.replace("__REPORT_DATA__",safe)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input",type=Path)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    if args.output.suffix.lower()!=".html" or args.input.resolve()==args.output.resolve():
        parser.error("Gebruik een apart HTML-uitvoerbestand")
    try:
        html=build(json.loads(args.input.read_text(encoding="utf-8-sig")))
        args.output.write_text(html,encoding="utf-8")
        print(args.output)
    except (OSError,ValueError,TypeError) as error:
        parser.error(str(error))
