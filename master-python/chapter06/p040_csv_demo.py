import csv

opts = {"newline": "", "encoding": "utf-8"}
with open("students.csv", **opts) as f:
    rows = list(csv.DictReader(f))

pune = [r for r in rows if r["city"] == "Pune"]
avg = sum(int(r["marks"]) for r in rows) / len(rows)
print(len(rows), "rows; Pune:", [r["name"] for r in pune])
print(f"Average: {avg:.2f}")

with open("pune.csv", "w", **opts) as f:
    cols = ["name", "marks"]               # drop "city"
    writer = csv.DictWriter(f, cols, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(pune)
print(open("pune.csv", encoding="utf-8").read().strip())
