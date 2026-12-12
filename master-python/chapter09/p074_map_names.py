words = [" Pen ", "ink", " BAG"]
print(list(map(str.strip, words)))
print(sorted(map(str.lower, map(str.strip, words))))
print(max(words, key=lambda w: len(w.strip())))
