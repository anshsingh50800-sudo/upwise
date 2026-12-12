squares = [n * n for n in range(10) if n % 2 == 0]
words = ["apple", "kiwi", "banana", "kiwi"]
lengths = {w: len(w) for w in words}      # dict
initials = {w[0] for w in words}          # set
upper = [w.upper() if len(w) > 4 else w for w in words]
print(squares)
print(lengths)
print(sorted(initials))
print(upper)
