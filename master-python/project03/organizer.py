import shutil, sys
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
    "Documents": {".pdf", ".docx", ".txt", ".xlsx"},
    "Archives": {".zip", ".rar", ".7z", ".gz"},
    "Audio": {".mp3", ".wav", ".m4a"},
}

def category_for(path: Path) -> str:
    ext = path.suffix.lower()
    for name, extensions in CATEGORIES.items():
        if ext in extensions:
            return name
    return "Other"

def unique_target(target: Path) -> Path:
    n = 1
    while target.exists():                 # never overwrite
        target = target.with_stem(f"{target.stem} ({n})")
        n += 1
    return target

def organise(folder: Path, apply: bool = False) -> dict:
    if not folder.is_dir():
        raise NotADirectoryError(folder)
    moved = {}
    for item in sorted(folder.iterdir()):
        if item.is_dir() or item.name.startswith("."):
            continue                       # skip folders, hidden
        dest = folder / category_for(item)
        target = unique_target(dest / item.name)
        try:
            if apply:
                dest.mkdir(exist_ok=True)
                shutil.move(item, target)
        except OSError as e:               # locked / no permission
            print(f"  ✗ skipped {item.name}: {e}")
            continue
        rel = target.relative_to(folder)
        print(f"{item.name:<12} -> {rel}")
        moved[dest.name] = moved.get(dest.name, 0) + 1
    return moved

if __name__ == "__main__":
    folder = Path(sys.argv[1])
    print(organise(folder, apply="--apply" in sys.argv))
