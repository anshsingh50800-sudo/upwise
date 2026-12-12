import re

text = "Order #A123 on 2026-12-05, mail asha@example.com"
print(re.search(r"#(\w+)", text).group(1))     # first match
print(re.findall(r"\d{4}-\d\d-\d\d", text))    # all matches

DATE = r"(?P<y>\d{4})-(?P<m>\d\d)-(?P<d>\d\d)"
m = re.search(DATE, text)
print(m["d"], m["m"], m["y"])                  # named groups

print(re.sub(r"[\w.]+@[\w.]+", "<hidden>", text))

PHONE = re.compile(r"(?:\+91[-\s]?)?[6-9]\d{9}")
for p in ["9876543210", "+91 9876543210", "12345"]:
    print(p, bool(PHONE.fullmatch(p)))          # validation
