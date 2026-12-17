"""Render een gecontroleerde opt-in als HTML-fragment voor de gekozen omgeving."""
import argparse
from html import escape
import json
from pathlib import Path
import re


FIELDS = {
    "offerTitle": 100, "deliveryText": 240, "submitLabel": 60,
    "testEvidenceRef": 120, "publishEvidenceRef": 120,
}


def validate(config):
    if not isinstance(config, dict) or type(config.get("contractVersion")) is not int or config["contractVersion"] != 1:
        raise ValueError("gebruik een geldige opt-in-overdracht met contractVersion 1")
    state = config.get("state")
    if state not in ("draft", "ready", "live", "paused"):
        raise ValueError("ongeldige opt-in-status")
    for key, pattern in {
        "campaignId": r"[a-z0-9][a-z0-9_-]{1,63}",
        "siteOrigin": r"https://[a-z0-9.-]+",
        "submitPath": r"/(?!/)[A-Za-z0-9/_-]+",
        "privacyPath": r"/(?!/)[A-Za-z0-9/_-]+(?:[.]html)?",
    }.items():
        value = config.get(key)
        optional = key in ("submitPath", "privacyPath") and state in ("draft", "paused")
        if value is None and optional:
            continue
        if not isinstance(value, str) or not re.fullmatch(pattern, value):
            raise ValueError(f"ongeldige {key}")
    for key, maximum in FIELDS.items():
        value = config.get(key)
        required = state in ("ready", "live") and (key != "publishEvidenceRef" or state == "live")
        if value is None and not required:
            continue
        if not isinstance(value, str) or not value.strip() or len(value) > maximum:
            raise ValueError(f"ongeldige {key}")
    return state


def render(config, environment, site_origin):
    state = validate(config)
    if environment == "production" and state != "live":
        return ""
    if config["siteOrigin"] != site_origin:
        raise ValueError("de gekozen HTTPS-origin wijkt af van de overdracht")
    if environment == "preview":
        title = escape(config.get("offerTitle", "Voorbeeld van de opt-in"))
        delivery = escape(config.get("deliveryText", "Hier komt de uitleg over de toezending."))
        return f'<section class="lead-optin"><h2>{title}</h2><p>{delivery}</p><p>Besloten proefversie</p></section>\n'

    template = (Path(__file__).parent / "opt-in.html").read_text(encoding="utf-8")
    return re.sub(r"\{\{([A-Za-z]+)\}\}", lambda match: escape(config[match.group(1)], quote=True), template)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("handoff", type=Path)
    parser.add_argument("--environment", choices=("preview", "production"), required=True)
    parser.add_argument("--site-origin", required=True, help="De bevestigde HTTPS-origin uit de websiteconfiguratie.")
    args = parser.parse_args()
    try:
        config = json.loads(args.handoff.read_text(encoding="utf-8"))
        print(render(config, args.environment, args.site_origin), end="")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
