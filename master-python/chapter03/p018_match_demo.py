def describe(status):
    match status:
        case 200 | 201:
            return "success"
        case 404:
            return "not found"
        case int(code) if 500 <= code < 600:
            return f"server error {code}"
        case _:
            return "unknown"

for s in (201, 503, "?"):
    print(s, "->", describe(s))
