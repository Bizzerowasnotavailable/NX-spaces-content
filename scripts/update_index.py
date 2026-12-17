#!/usr/bin/env python3
"""Build or check index.json for the NX-spaces content repository.

Usage:
    python3 scripts/update_index.py          # write index.json from packs/
    python3 scripts/update_index.py --check  # fail if index.json is out of date
"""

import hashlib
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK_DIR = ROOT / "packs"
INDEX_PATH = ROOT / "index.json"


def pretty_name(stem: str) -> str:
    out = []
    cap = True
    for ch in stem:
        if ch in "_-.":
            out.append(" ")
            cap = True
        else:
            out.append(ch.upper() if cap else ch.lower())
            cap = False
    return "".join(out).strip() or stem


def parse_ini(text: str) -> dict:
    meta = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise ValueError(f"bad pack.ini line: {raw!r}")
        key, value = line.split("=", 1)
        meta[key.strip().lower()] = value.strip()
    return meta


def build_entries():
    entries = []
    if not PACK_DIR.is_dir():
        return entries
    for pack in sorted(PACK_DIR.glob("*.nxgame")):
        stem = pack.stem
        try:
            with zipfile.ZipFile(pack) as zf:
                try:
                    ini = zf.read("pack.ini").decode("utf-8")
                except KeyError:
                    ini = ""
        except zipfile.BadZipFile as exc:
            raise ValueError(f"packs/{pack.name} is not a valid pack: {exc}") from exc
        meta = parse_ini(ini)
        data = pack.read_bytes()
        entry = {
            "id": stem,
            "title": meta.get("title") or pretty_name(stem),
            "author": meta.get("author", ""),
            "version": meta.get("version", ""),
            "description": meta.get("description", ""),
            "file": f"packs/{stem}.nxgame",
            "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
        }
        if (ROOT / "games" / stem / "activity.png").is_file():
            entry["icon"] = f"games/{stem}/activity.png"
        entries.append(entry)
    return entries


def render() -> str:
    index = {"version": 1, "games": build_entries()}
    return json.dumps(index, indent=2, ensure_ascii=True) + "\n"


def main() -> int:
    check = "--check" in sys.argv[1:]
    try:
        text = render()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if check:
        current = INDEX_PATH.read_text(encoding="utf-8") if INDEX_PATH.exists() else ""
        if current.replace("\r\n", "\n") != text:
            print("index.json is out of date. Run: python3 scripts/update_index.py", file=sys.stderr)
            return 1
        print("index.json is up to date")
        return 0
    INDEX_PATH.write_text(text, encoding="utf-8", newline="\n")
    count = len(json.loads(text)["games"])
    print(f"wrote {INDEX_PATH} ({count} game(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
