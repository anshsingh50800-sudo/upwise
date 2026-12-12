import csv, json
from pathlib import Path

def load_orders(path):
    good, bad = [], 0
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                row["amount"] = float(row["amount"])
                good.append(row)
            except ValueError:
                bad += 1                # skip, but count
    return good, bad

def summarise(orders):
    summary = {}
    for o in orders:
        if o["status"] != "paid" or o["amount"] <= 1000:
            continue
        city = o["city"]
        c = summary.setdefault(city, {"n": 0, "total": 0})
        c["n"] += 1
        c["total"] += o["amount"]
    return summary

orders, bad = load_orders(Path("orders.csv"))
report = json.dumps(summarise(orders))
Path("report.json").write_text(report)
print(f"{len(orders)} valid, {bad} skipped:", report)
