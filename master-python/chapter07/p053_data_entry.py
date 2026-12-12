import logging

logging.basicConfig(level=logging.INFO,
                    format="%(levelname)s: %(message)s")
log = logging.getLogger("entry")

def parse(line: str) -> dict:
    parts = [p.strip() for p in line.split(",")]
    if len(parts) != 3:
        raise ValueError("need: name, age, city")
    name, age, city = parts
    if not age.isdigit() or not 0 < int(age) < 130:
        raise ValueError(f"bad age {age!r}")
    return {"name": name.title(), "age": int(age),
            "city": city.title()}

records = []
while (line := input("name, age, city (blank=stop): ")):
    try:
        records.append(parse(line))
        log.info("saved %s", records[-1]["name"])
    except ValueError as e:
        log.warning("rejected: %s", e)
print(f"{len(records)} records:", records)
