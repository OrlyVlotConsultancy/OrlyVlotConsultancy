"""Controleer de release en HTTP-inhoud op de afgesproken openbare HTTPS-host."""

import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


class GeenRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class Paginainhoud(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_titel = False
        self.in_body = False
        self.onzichtbaar = []
        self.titel = []
        self.tekst = []

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "template", "noscript"}:
            self.onzichtbaar.append(tag)
        elif tag == "title":
            self.in_titel = True
        elif tag == "body":
            self.in_body = True

    def handle_endtag(self, tag):
        if self.onzichtbaar and tag == self.onzichtbaar[-1]:
            self.onzichtbaar.pop()
        elif tag == "title":
            self.in_titel = False
        elif tag == "body":
            self.in_body = False

    def handle_data(self, data):
        if self.onzichtbaar:
            return
        if self.in_titel:
            self.titel.append(data)
        elif self.in_body:
            self.tekst.append(data)


def oorsprong(url):
    parsed = urlsplit(url)
    host = parsed.hostname or ""
    if (
        parsed.scheme != "https"
        or parsed.netloc != host
        or not re.fullmatch(r"[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z][a-z0-9-]*", host)
        or any(host == domein or host.endswith("." + domein)
               for domein in ("chatgpt.site", "localhost", "local", "internal"))
        or parsed.path not in ("", "/")
        or parsed.query
        or parsed.fragment
    ):
        raise ValueError("gebruik de openbare HTTPS-hoofd-URL van de afgesproken host")
    return f"https://{host}"


def geldig_pad(pad):
    parsed = urlsplit(pad)
    if (
        not pad.startswith("/")
        or pad.startswith("//")
        or "\\" in pad
        or any(karakter.isspace() for karakter in pad)
        or parsed.path != pad
    ):
        raise ValueError(f"ongeldig pad op de gekozen host: {pad}")
    return pad


def ophalen(url, limiet):
    verzoek = Request(url, headers={"Cache-Control": "no-cache", "User-Agent": "WebsiteReleaseControle/1"})
    with build_opener(GeenRedirects()).open(verzoek, timeout=10) as antwoord:
        return antwoord.status, antwoord.headers.get_content_type(), antwoord.read(limiet)


def vereis_tekst(waarde, veld):
    if not isinstance(waarde, str) or not waarde.strip():
        raise ValueError(f"{veld} ontbreekt")
    return waarde


def controleer(dossier, lees=ophalen):
    if not isinstance(dossier, dict):
        raise ValueError("het controledossier moet een JSON-object zijn")
    origin = oorsprong(vereis_tekst(dossier.get("url"), "url"))
    release = vereis_tekst(dossier.get("release"), "bouw-ID")
    vereis_tekst(dossier.get("deployment"), "deployment-ID van de host")
    paginas = dossier.get("pages")
    assets = dossier.get("assets")
    if not isinstance(paginas, dict) or "/" not in paginas or not isinstance(assets, dict):
        raise ValueError("pages moet de homepage bevatten en assets moet een object zijn")
    for routes in (paginas, assets):
        for pad, verwachting in routes.items():
            geldig_pad(pad)
            vereis_tekst(verwachting, pad)

    def lees_pad(pad, mime, limiet):
        status, type_inhoud, inhoud = lees(origin + pad, limiet)
        if status != 200 or type_inhoud != mime or not inhoud:
            raise ValueError(f"{pad}: verwacht HTTP 200 met {mime}, kreeg {status} met {type_inhoud}")
        return inhoud

    marker = json.loads(lees_pad("/_website-release.json", "application/json", 4096))
    if marker != {"release": release}:
        raise ValueError("de live bouw-ID wijkt af van de verwachte release")

    for pad, tekst in paginas.items():
        html = Paginainhoud()
        html.feed(lees_pad(pad, "text/html", 2_000_000).decode("utf-8"))
        inhoud = " ".join(" ".join(html.tekst).split())
        if not "".join(html.titel).strip() or " ".join(tekst.split()) not in inhoud:
            raise ValueError(f"{pad}: titel of verwachte pagina-inhoud ontbreekt")

    for pad, mime in assets.items():
        lees_pad(pad, mime, 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dossier", type=Path)
    args = parser.parse_args()
    try:
        dossier = json.loads(args.dossier.read_text(encoding="utf-8"))
        controleer(dossier)
    except (OSError, URLError, ValueError) as fout:
        parser.exit(1, f"Publicatie open: {fout}\n")
    print(f"Release, pagina-inhoud en assets gecontroleerd op {dossier['url']}.")


if __name__ == "__main__":
    main()
