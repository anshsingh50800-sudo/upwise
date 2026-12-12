import functools
from collections import Counter
from pathlib import Path

def counted(stage):                         # decorator
    @functools.wraps(stage)
    def wrapper(items, *args):
        n = 0
        for item in stage(items, *args):
            n += 1
            yield item
        print(f"  {stage.__name__}: {n} items")
    return wrapper

@counted
def read_lines(path):
    with open(path, encoding="utf-8") as f:
        yield from (line.rstrip() for line in f)

@counted
def only(lines, level):
    return (ln for ln in lines if f" {level} " in ln)

@counted
def messages(lines):
    return (ln.split(" ", 2)[2] for ln in lines)

pipeline = messages(only(read_lines("app.log"), "ERROR"))
print(Counter(pipeline).most_common())
