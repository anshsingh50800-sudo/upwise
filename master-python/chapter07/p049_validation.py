def read_age(text: str) -> int:
    if not text.strip().isdigit():
        raise ValueError(f"not a whole number: {text!r}")
    age = int(text)
    if not 0 < age < 130:
        raise ValueError(f"out of range: {age}")
    return age

for t in ("34", "abc", "200"):
    try:
        print("OK", read_age(t))
    except ValueError as e:
        print("Rejected:", e)
