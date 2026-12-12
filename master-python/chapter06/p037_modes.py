with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("Line one\n")
    f.write("नमस्ते — Unicode works\n")

with open("notes.txt", "a", encoding="utf-8") as f:
    print("Appended line", file=f)    # print can write too

with open("notes.txt", encoding="utf-8") as f:
    print(f.read())
