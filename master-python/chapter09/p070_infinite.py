from itertools import islice

def numbers():                    # infinite generator
    n = 1
    while True:
        yield n
        n += 1

evens = (n for n in numbers() if n % 2 == 0)
print(list(islice(evens, 5)))     # take only five
