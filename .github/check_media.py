"""Verify the public gallery layout without publishing or rewriting photos."""

import json
import re
import unicodedata
from pathlib import Path

albums = list(Path("gallery").iterdir())
if not albums:
    raise SystemExit("The gallery is empty.")
total = 0
for album in albums:
    if not album.is_dir() or album.is_symlink():
        raise SystemExit(f"Expected an album directory: {album}")
    names = set()
    for photo in album.iterdir():
        suffix = photo.suffix.lower()
        if photo.is_symlink() or not photo.is_file() or suffix not in {".webp", ".png", ".jpg", ".jpeg"}:
            raise SystemExit(f"Unsupported gallery entry: {photo}")
        with photo.open("rb") as source:
            header = source.read(12)
        valid = {
            ".png": header.startswith(b"\x89PNG\r\n\x1a\n"),
            ".webp": header.startswith(b"RIFF") and header[8:] == b"WEBP",
        }.get(suffix, header.startswith(b"\xff\xd8\xff"))
        if not valid:
            raise SystemExit(f"Image header does not match extension: {photo}")
        # Match scripts/media.mjs in the website project.
        name = unicodedata.normalize("NFKD", photo.stem)
        name = "".join(c for c in name if not unicodedata.category(c).startswith("M"))
        name = re.sub("[^a-z0-9_-]+", "-", name.lower()).strip("-")
        if name and name in names:
            raise SystemExit(f"{photo} would duplicate {name}.webp")
        names.add(name)
        total += 1
    if not names:
        raise SystemExit(f"Empty gallery: {album}")

inventory = json.loads(Path("website.json").read_text(encoding="utf-8"))
if not isinstance(inventory, dict) or not inventory:
    raise SystemExit("Expected a website inventory.")
for sources in inventory.values():
    for source in sources:
        target = Path("website") / (Path(source).stem + ".webp")
        if not target.is_file():
            raise SystemExit(f"Missing website image: {target}")
print(f"Checked {total} photos in {len(albums)} albums and {len(inventory)} website records.")
