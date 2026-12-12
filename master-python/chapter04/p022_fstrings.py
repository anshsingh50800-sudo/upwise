text = "  Learn Python, build things  "
print(text.strip().lower().replace("python", "Py"))
print("a,b,c".split(","), "-".join(["2026", "12", "12"]))
print("report.pdf".endswith(".pdf"), "42".isdigit())
price, item = 1234.5, "Laptop"
print(f"{item:<8}|{price:>10,.2f}|{0.256:.1%}")
