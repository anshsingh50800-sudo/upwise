import time
from concurrent.futures import (ThreadPoolExecutor,
                                ProcessPoolExecutor)

def download(n):                 # I/O-bound: mostly waiting
    time.sleep(0.5)
    return f"file{n}"

def crunch(n):                   # CPU-bound: pure calculation
    return sum(i * i for i in range(n))

if __name__ == "__main__":
    t = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as pool:
        files = list(pool.map(download, range(4)))
    secs = time.perf_counter() - t
    print(files, f"{secs:.1f} s with threads")

    t = time.perf_counter()
    with ProcessPoolExecutor() as pool:
        totals = list(pool.map(crunch, [2_000_000] * 4))
    print(len(totals), "results using processes")
