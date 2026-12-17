#!/usr/bin/env python3
"""Check game source folders and compare them with their packed .nxgame files.

Usage:
    python3 scripts/check_packs.py
"""

import re
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAMES = ROOT / "games"
PACKS = ROOT / "packs"
REQUIRED = ("activity.png", "map.nxmap", "main.lua")
OPTIONAL = ("pack.ini",)
ALLOWED = set(REQUIRED + OPTIONAL)
ID_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*$")
MAX_PNG = 4 * 1024 * 1024
MAX_MAP = 2 * 1024 * 1024
MAX_LUA = 2 * 1024 * 1024
MAX_INI = 8 * 1024


def check_game(game_dir: Path) -> None:
    gid = game_dir.name
    if not ID_RE.match(gid):
        raise ValueError("folder name must use lowercase letters, digits, '_' or '-'")
    for name in REQUIRED:
        if not (game_dir / name).is_file():
            raise ValueError(f"missing {name}")
    files = sorted(p.name for p in game_dir.iterdir() if p.is_file())
    extra = [n for n in files if n not in ALLOWED]
    if extra:
        raise ValueError(f"unexpected files: {', '.join(extra)}")
    subdirs = [p.name for p in game_dir.iterdir() if p.is_dir()]
    if subdirs:
        raise ValueError(f"unexpected folders: {', '.join(subdirs)}")

    png = (game_dir / "activity.png").read_bytes()
    if len(png) > MAX_PNG:
        raise ValueError("activity.png is larger than 4 MB")
    if len(png) < 33 or png[:8] != b"\x89PNG\r\n\x1a\n" or png[12:16] != b"IHDR":
        raise ValueError("activity.png is not a valid PNG")
    width, height = struct.unpack(">II", png[16:24])
    if not (1 <= width <= 2048 and 1 <= height <= 2048):
        raise ValueError("activity.png size must be 1..2048")
    if width != height:
        raise ValueError("activity.png must be square")
    if (game_dir / "map.nxmap").stat().st_size > MAX_MAP:
        raise ValueError("map.nxmap is larger than 2 MB")
    if (game_dir / "main.lua").stat().st_size > MAX_LUA:
        raise ValueError("main.lua is larger than 2 MB")
    if (game_dir / "pack.ini").exists() and (game_dir / "pack.ini").stat().st_size > MAX_INI:
        raise ValueError("pack.ini is larger than 8 KB")

    pack = PACKS / f"{gid}.nxgame"
    if not pack.is_file():
        raise ValueError(f"missing packs/{gid}.nxgame (run: nxspaces pack games/{gid} packs/{gid}.nxgame)")
    with zipfile.ZipFile(pack) as zf:
        names = sorted(n for n in zf.namelist() if not n.endswith("/"))
        if names != sorted(files):
            raise ValueError(f"packs/{gid}.nxgame entries {names} do not match {sorted(files)}")
        for name in sorted(files):
            if zf.read(name) != (game_dir / name).read_bytes():
                raise ValueError(
                    f"packs/{gid}.nxgame is out of date for {name}; rebuild it with nxspaces pack"
                )


def main() -> int:
    if not GAMES.is_dir():
        print("error: no games/ folder", file=sys.stderr)
        return 1
    errors = 0
    ids = set()
    for game_dir in sorted(p for p in GAMES.iterdir() if p.is_dir()):
        try:
            check_game(game_dir)
            ids.add(game_dir.name)
            print(f"OK: {game_dir.name}")
        except Exception as exc:  # noqa: BLE001 - report every problem and keep going
            errors += 1
            print(f"FAIL: {game_dir.name}: {exc}", file=sys.stderr)
    if PACKS.is_dir():
        for pack in sorted(PACKS.glob("*.nxgame")):
            if pack.stem not in ids:
                errors += 1
                print(f"FAIL: packs/{pack.name} has no source folder games/{pack.stem}", file=sys.stderr)
    if errors:
        print(f"{errors} error(s)", file=sys.stderr)
        return 1
    print(f"all {len(ids)} game(s) OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
