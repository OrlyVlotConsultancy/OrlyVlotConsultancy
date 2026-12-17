"""Controleer of elke vastgelegde bronpagina en functie een geverifieerde doelrij heeft."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlparse


def rows(record, field, context):
    values = record.get(field)
    if not isinstance(values, list) or not values:
        raise ValueError(f"{context}: veld {field} moet een niet-lege lijst zijn")
    result = {}
    for value in values:
        if not isinstance(value, dict) or not present(value.get("id")):
            raise ValueError(f"{context}: elke rij in {field} heeft een id nodig")
        identifier = value["id"]
        if identifier in result:
            raise ValueError(f"{context}: dubbele id {identifier}")
        result[identifier] = value
    return result


def present(value):
    return isinstance(value, str) and bool(value.strip())


def url_exists_in_record(value):
    if not present(value):
        return False
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.hostname)


def evidence(record, directory, context, gaps):
    if not url_exists_in_record(record.get("url")):
        gaps.append(f"{context}: browser-URL ontbreekt")
    for viewport in ("desktop", "mobile"):
        name = record.get(viewport)
        if not present(name):
            gaps.append(f"{context}: {viewport}-bewijs ontbreekt")
            continue
        path = (directory / name).resolve()
        if not path.is_relative_to(directory) or not path.is_file():
            gaps.append(f"{context}: {viewport}-bewijs is geen lokaal bewijsbestand")
            continue
        with path.open("rb") as image:
            header = image.read(12)
        png = header.startswith(b"\x89PNG\r\n\x1a\n")
        jpeg = header.startswith(b"\xff\xd8\xff")
        webp = header.startswith(b"RIFF") and header[8:12] == b"WEBP"
        if not (png or jpeg or webp):
            gaps.append(f"{context}: {viewport}-bewijs moet een screenshot zijn (PNG, JPEG of WebP)")


def coverage(source, target, context, gaps):
    for identifier in source.keys() - target.keys():
        gaps.append(f"{context}: ontbrekende doelrij {identifier}")
    for identifier in target.keys() - source.keys():
        gaps.append(f"{context}: onbekende doelrij {identifier}")
    return sorted(source.keys() & target.keys())


def result(record, allowed_modes, context, gaps):
    mode = record.get("mode")
    if mode not in allowed_modes:
        gaps.append(f"{context}: onbekende of ontbrekende uitvoerwijze")
    elif mode != "behouden" and not present(record.get("approval")):
        gaps.append(f"{context}: akkoord voor {mode} ontbreekt")
    if record.get("status") != "geverifieerd" or not present(record.get("proof")):
        gaps.append(f"{context}: geteste werking of bewijs ontbreekt")


def check(source_path, target_path):
    source = rows(json.loads(source_path.read_text(encoding="utf-8")), "pages", "bron")
    target = rows(json.loads(target_path.read_text(encoding="utf-8")), "pages", "vergelijking")
    gaps = []
    matches = coverage(source, target, "pagina’s", gaps)
    for identifier, page in source.items():
        evidence(page, source_path.parent, f"bronpagina {identifier}", gaps)
        for part, details in rows(page, "parts", f"bronpagina {identifier}").items():
            if not present(details.get("label")):
                gaps.append(f"bronpagina {identifier}/{part}: bronlabel ontbreekt")
    for identifier in matches:
        comparison = target[identifier]
        if comparison.get("mode") == "weggelaten":
            result(comparison, {"weggelaten"}, f"pagina {identifier}", gaps)
            continue
        if comparison.get("mode") != "behouden":
            gaps.append(f"pagina {identifier}: kies behouden of weggelaten")
        evidence(comparison, target_path.parent, f"doelpagina {identifier}", gaps)
        source_parts = rows(source[identifier], "parts", f"bronpagina {identifier}")
        target_parts = rows(comparison, "parts", f"doelpagina {identifier}")
        for part in coverage(source_parts, target_parts, f"onderdelen {identifier}", gaps):
            result(target_parts[part], {"behouden", "link", "embed", "vervangen", "weggelaten"},
                   f"onderdeel {identifier}/{part}", gaps)
    return sorted(gaps)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bron", type=lambda path: Path(path).resolve())
    parser.add_argument("vergelijking", type=lambda path: Path(path).resolve())
    args = parser.parse_args()
    try:
        gaps = check(args.bron, args.vergelijking)
    except (OSError, ValueError, AttributeError, TypeError) as error:
        parser.exit(1, f"Nabouw onvolledig: {error}\n")
    if gaps:
        print("Nabouw onvolledig:")
        for gap in gaps:
            print(f"- {gap}")
        return 1
    print("Alle geregistreerde bronpagina’s en onderdelen hebben een geverifieerde doelrij.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
