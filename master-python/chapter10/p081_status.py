from http import HTTPStatus

for code in (200, 201, 404, 429, 503):
    s = HTTPStatus(code)
    kind = {2: "success", 4: "client", 5: "server"}[code // 100]
    print(code, s.phrase, "->", kind)
