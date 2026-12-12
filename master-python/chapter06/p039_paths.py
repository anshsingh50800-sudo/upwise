from pathlib import Path
import shutil

base = Path("project")
(base / "data").mkdir(parents=True, exist_ok=True)
report = base / "data" / "report.txt"     # / joins paths
report.write_text("ok", encoding="utf-8")

print(report.name, report.stem, report.suffix)
print(report.parent, report.exists())
print([p.name for p in base.rglob("*.txt")])
shutil.copy(report, base / "backup.txt")
print(sorted(p.name for p in base.iterdir()))
