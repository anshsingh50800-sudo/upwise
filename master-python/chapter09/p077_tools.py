from functools import lru_cache, partial
from itertools import chain, groupby

@lru_cache(maxsize=None)          # remember results
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(80), partial(int, base=2)("1011"))
print(list(chain([1, 2], (3,), "ab")))
words = ["apple", "avocado", "banana"]   # sorted first!
for letter, grp in groupby(words, key=lambda w: w[0]):
    print(letter, list(grp))
