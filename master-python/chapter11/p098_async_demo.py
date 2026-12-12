import asyncio
import time

async def fetch(name, seconds):
    print("start", name)
    await asyncio.sleep(seconds)   # not time.sleep()!
    print("done ", name)
    return seconds

async def main():
    t = time.perf_counter()
    results = await asyncio.gather(fetch("prices", 1.0),
                                   fetch("stock", 0.5),
                                   fetch("news", 0.8))
    secs = time.perf_counter() - t
    print(results, f"{secs:.1f} s, not 2.3 s")

asyncio.run(main())
