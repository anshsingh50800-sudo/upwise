s = "PYTHON"
print(s[0], s[-1], s[1:4], s[:2], s[::2], s[::-1])
try:
    s[0] = "J"                  # strings cannot change
except TypeError as e:
    print("Error:", e)
s = "J" + s[1:]                 # build a new string instead
print(s)
