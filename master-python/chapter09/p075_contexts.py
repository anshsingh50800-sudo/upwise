import time
from contextlib import contextmanager

class Timer:                              # class-based
    def __enter__(self):
        self.start = time.perf_counter()
        return self
    def __exit__(self, exc_type, exc, tb):
        self.seconds = time.perf_counter() - self.start
        return False                      # don't hide errors

@contextmanager                           # generator-based
def status(task):
    print(f"[start] {task}")
    try:
        yield
    finally:
        print(f"[done ] {task}")

with Timer() as t, status("report"):
    total = sum(range(100_000))
print(total, t.seconds < 1)
