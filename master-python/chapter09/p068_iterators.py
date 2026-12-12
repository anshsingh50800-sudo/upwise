it = iter(["a", "b"])
print(next(it), next(it), next(it, "done"))

class Countdown:
    """Iterator that counts down to 1."""
    def __init__(self, start):
        self.current = start
    def __iter__(self):
        return self                 # an iterator is iterable
    def __next__(self):
        if self.current < 1:
            raise StopIteration
        self.current -= 1
        return self.current + 1

print(list(Countdown(3)))
