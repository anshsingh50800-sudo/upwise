from pathlib import Path
Path("log.txt").write_text("Python\n3.13\nfiles\n")

with open("log.txt", encoding="utf-8") as f:
    first = f.readline()            # one line, keeps \n
    print(repr(first), f.tell())    # pointer position
    rest = f.readlines()            # remaining lines
    print(rest)
    f.seek(0)                       # back to the start
    for number, line in enumerate(f, start=1):
        print(number, line.rstrip())
