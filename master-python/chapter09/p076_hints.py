def average(values: list[float]) -> float:
    return sum(values) / len(values)

def find_user(uid: int, db: dict[int, str]) -> str | None:
    return db.get(uid)            # may return None

def label(x: int | float) -> str:            # a union
    return f"{x:,.2f}"

print(average([2.0, 4.5]), find_user(7, {}), label(1234))
