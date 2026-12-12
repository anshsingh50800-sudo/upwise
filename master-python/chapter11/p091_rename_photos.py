import sys
from datetime import date
from pathlib import Path

def rename_photos(folder: Path, prefix: str, dry_run=True):
    exts = {".jpg", ".jpeg"}
    images = sorted(p for p in folder.iterdir()
                    if p.suffix.lower() in exts)
    for n, old in enumerate(images, start=1):
        ext = old.suffix.lower()
        new = old.with_name(f"{prefix}_{n:03d}{ext}")
        print(("would rename" if dry_run else "renamed"),
              old.name, "->", new.name)
        if not dry_run:
            old.rename(new)
    return len(images)

tag = f"trip_{date(2026, 12, 12):%Y%m%d}"
apply = "--apply" in sys.argv
n = rename_photos(Path("photos"), tag, dry_run=not apply)
print(n, "files", "renamed" if apply else "(dry run)")
