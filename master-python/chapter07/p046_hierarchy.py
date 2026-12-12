for task in ("index", "key"):
    try:
        if task == "index":
            [1, 2][5]
        else:
            {"a": 1}["b"]
    except LookupError as e:          # the parent class
        print(type(e).__name__, "caught:", e)
