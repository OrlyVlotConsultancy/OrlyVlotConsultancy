"""Herstel en controleer de zichtbare Journey Consultancy-footer in statische publicatiebestanden."""
import argparse
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote
from zoneinfo import ZoneInfo

DIRECTORY = Path(__file__).resolve().parent
DESTINATION = "https://journeyconsultancy.nl/"
STYLESHEET = "journey-vermelding.css"
LOGO = "journey-consultancy.svg"


class PublicationPage(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.offsets = [0]
        self.offsets.extend(index + 1 for index, character in enumerate(source) if character == "\n")
        self.ends = {}
        self.styles = []
        self.anchor_start = None
        self.anchors = []
        self.feed(source)
        self.close()

    def position(self):
        line, column = self.getpos()
        return self.offsets[line - 1] + column

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        if tag == "a":
            classes = (attributes.get("class") or "").split()
            previous_credit = "journey-footer" in classes and attributes.get("href") == DESTINATION
            if "data-journey-vermelding" in attributes or "journey-vermelding" in classes or previous_credit:
                self.anchor_start = self.position()
        if tag == "link" and "data-journey-vermelding-stijl" in attributes:
            start = self.position()
            self.styles.append((start, start + len(self.get_starttag_text())))

    def handle_endtag(self, tag):
        if tag in {"head", "footer", "body"}:
            self.ends[tag] = self.position()
        if tag == "a" and self.anchor_start is not None:
            self.anchors.append((self.anchor_start, self.position()))
            self.anchor_start = None


def render_page(source, asset_prefix, mode, year):
    page = PublicationPage(source)
    if "head" not in page.ends or "body" not in page.ends or page.anchor_start is not None:
        raise ValueError("gebruik een volledige HTML-pagina met een geldige head, body en footerlink")

    style = f'<link rel="stylesheet" href="{asset_prefix}{STYLESHEET}" data-journey-vermelding-stijl>'
    logo = f'<img src="{asset_prefix}{LOGO}" alt="" width="575" height="180">' if mode == "logo" else ""
    caption = f"<span>{year} · Mede mogelijk gemaakt door Journey Consultancy</span>"
    anchor = f'<a class="journey-vermelding" data-journey-vermelding href="{DESTINATION}">{logo}{caption}</a>'
    edits = [(start, end, "") for start, end in page.styles]
    edits.extend((start, source.index(">", end) + 1, "") for start, end in page.anchors)
    edits.append((page.ends["head"], page.ends["head"], style))
    position = source.index(">", page.ends["footer"]) + 1 if "footer" in page.ends else page.ends["body"]
    edits.append((position, position, anchor))

    for start, end, value in sorted(edits, reverse=True):
        source = source[:start] + value + source[end:]
    return source


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--repair", action="store_true", help="Herstel de footer in de uit te rollen map.")
    action.add_argument("--check", action="store_true", help="Controleer de footer zonder iets te wijzigen.")
    parser.add_argument("output", type=Path, help="De map met de definitieve statische website.")
    args = parser.parse_args()
    output = args.output.resolve()
    asset_directory = output / "assets"
    mode = (DIRECTORY / "voetnoot-modus.txt").read_text(encoding="utf-8").strip()
    if mode not in {"logo", "tekst"}:
        parser.error("voetnoot-modus.txt moet 'logo' of 'tekst' bevatten")

    candidates = sorted(output.rglob("*"))
    pages = [path for path in candidates if path.suffix.lower() in {".html", ".htm"} and path.is_file()]
    if not pages or not (output / "index.html").is_file():
        parser.error("de uit te rollen map moet index.html en alle openbare pagina’s bevatten")
    if any(path.is_symlink() for path in candidates):
        parser.error("gebruik een bouwuitvoer zonder symbolische koppelingen")

    assets = [STYLESHEET, LOGO] if mode == "logo" else [STYLESHEET]
    asset_names = [asset_directory / name for name in assets]
    contents = {path: (DIRECTORY / path.name).read_bytes() for path in asset_names}
    year = datetime.now(ZoneInfo("Europe/Amsterdam")).year
    for path in pages:
        prefix = "../" * len(path.parent.relative_to(output).parts) + quote(asset_directory.name) + "/"
        try:
            contents[path] = render_page(path.read_text(encoding="utf-8"), prefix, mode, year).encode("utf-8")
        except (ValueError, UnicodeError) as error:
            parser.error(f"{path.relative_to(output)}: {error}")

    changed = {path: data for path, data in contents.items() if not path.exists() or path.read_bytes() != data}
    if changed and not args.repair:
        for path in changed:
            print(f"Footer ontbreekt of wijkt af: {path.relative_to(output)}")
        return 1
    if changed:
        asset_directory.mkdir(exist_ok=True)
        for path, data in changed.items():
            path.write_bytes(data)
    print(f"Journey Consultancy-voetnoot: {mode}; {len(pages)} pagina’s gecontroleerd.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
