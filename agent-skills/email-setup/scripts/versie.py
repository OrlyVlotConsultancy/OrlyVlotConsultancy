"""Lees de actieve skill, controleer de openbare versie of vul lokaal feedback aan."""
import argparse
import json
from pathlib import Path
import re
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://raw.githubusercontent.com/OrlyVlotConsultancy/OrlyVlotConsultancy/"


def number(value):
    if not isinstance(value, str) or not re.fullmatch(r"(?:0|[1-9]\d{0,7})(?:\.(?:0|[1-9]\d{0,7})){2}", value, re.ASCII):
        raise ValueError("Ongeldig versienummer")
    return tuple(map(int, value.split(".")))


def identity():
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8-sig")
    match = re.search(r"^name: ([a-z0-9-]+)$", text.split("---", 2)[1], re.M)
    line = re.search(r"^Skillcode: ([a-z0-9-]+) · Versie: (\S+)$", text, re.M)
    if not match or not line or match[1] != line[1] or match[1] not in ("email-setup", "maak-een-website"):
        raise ValueError("Skillidentiteit ontbreekt of wijkt af")
    number(line[2])
    return {"skill": match[1], "skillversie": line[2]}


def compare(local, remote):
    if not isinstance(remote, dict) or remote.get("skill") != local["skill"]:
        raise ValueError("Onjuiste skill")
    before, after = number(local["skillversie"]), number(remote.get("skillversie"))
    return {**local, "beschikbaar": remote["skillversie"],
            "status": "update beschikbaar" if before < after else "lokaal nieuwer" if before > after else "actueel"}


def attach(local, report):
    if not isinstance(report, dict) or any(k in report and report[k] != v for k,v in local.items()):
        raise ValueError("Ander rapport of andere versie. Behoud de oorspronkelijke test.")
    return {**report, **local}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("--lokaal", action="store_true", help="Toon alleen de lokale identiteit")
    mode.add_argument("--rapport", action="store_true", help="Vul lokaal JSON van stdin aan, schrijf naar stdout")
    args = cli.parse_args()
    local = identity()
    if args.rapport:
        return attach(local, json.load(sys.stdin))
    if args.lokaal:
        return local
    url = BASE + local["skill"] + "/versie.json"
    try:
        req = urllib.request.Request(url, headers={"Cache-Control": "no-cache", "Accept": "application/json"})
        with urllib.request.build_opener(NoRedirect).open(req, timeout=5) as response:
            data = response.read(4097)
        if len(data) > 4096:
            raise ValueError("Te groot")
        return compare(local, json.loads(data))
    except (OSError, ValueError, RecursionError):
        return {**local, "status": "niet gecontroleerd"}


if __name__ == "__main__":
    try:
        print(json.dumps(main(), ensure_ascii=True))
    except (ValueError, OSError, IndexError):
        sys.exit("Controleer de lokale skillidentiteit en eventuele rapportvelden. Geen rapport gemaakt.")
