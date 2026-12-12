import csv, json
from pathlib import Path

def summarise(rows):
    totals = {}
    for r in rows:
        k, amount = r["region"], float(r["amount"])
        totals[k] = totals.get(k, 0) + amount
    ranked = sorted(totals.items(), key=lambda kv: -kv[1])
    return dict(ranked)

def run(inbox: Path, outbox: Path) -> Path:
    rows = []
    for f in sorted(inbox.glob("*.csv")):
        with f.open(newline="", encoding="utf-8") as fh:
            rows += list(csv.DictReader(fh))
    outbox.mkdir(exist_ok=True)
    out = outbox / "report.json"
    out.write_text(json.dumps(summarise(rows)))
    return out

if __name__ == "__main__":
    print(run(Path("inbox"), Path("outbox")).read_text())
