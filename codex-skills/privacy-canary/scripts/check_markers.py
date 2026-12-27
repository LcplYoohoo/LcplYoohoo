"""Check one synthetic text export without echoing its contents."""
import argparse
import html
from pathlib import Path
import re
from urllib.parse import unquote


def decode_layers(text):
    for _ in range(3):
        decoded = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m[1], 16)), text)
        decoded = html.unescape(unquote(decoded))
        if decoded == text:
            break
        yield decoded
        text = decoded


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--control", required=True)
    parser.add_argument("--deny", action="append", required=True)
    args = parser.parse_args()
    markers = [args.control, *args.deny]
    if any(not m.strip() for m in markers) or len(set(markers)) != len(markers):
        parser.error("Use distinct nonempty markers.")
    try:
        text = args.file.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError):
        parser.error("Expected a readable UTF-8 text fixture.")

    found = {m for m in markers if m in text}
    for layer in decode_layers(text):
        found.update(m for m in markers if m in layer)
    hits = [i for i, marker in enumerate(args.deny, 1) if marker in found]
    if hits:
        print("Forbidden marker indices:", *hits)
        return 1
    if args.control not in found:
        print("Inconclusive: control absent.")
        return 2
    print("Control present. No listed forbidden markers detected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
