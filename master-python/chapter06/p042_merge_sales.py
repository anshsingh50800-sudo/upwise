import csv, json
from pathlib import Path

totals, errors = {}, []
for path in sorted(Path(".").glob("sales_*.csv")):
    with path.open(newline="", encoding="utf-8") as f:
        for n, row in enumerate(csv.DictReader(f), 2):
            try:
                v = int(row["qty"]) * float(row["price"])
            except (ValueError, KeyError) as e:
                errors.append(f"{path.name}:{n} {e}")
                continue
            item = row["item"]
            totals[item] = totals.get(item, 0) + v

Path("totals.json").write_text(json.dumps(totals))
print(totals)
print("Skipped:", errors)
