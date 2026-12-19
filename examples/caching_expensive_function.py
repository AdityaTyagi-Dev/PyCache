import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pycache.decorators import cache
from time import sleep, perf_counter

@cache(ttl=60, maxsize=128)
def process_data(number):
    print("Processing data...")

    # Simulate an expensive computation
    sleep(2)
    return number ** 3

start = perf_counter()
print("Result:", process_data(10))
print("Time:", round(perf_counter() - start, 2), "seconds")

start = perf_counter()
print("Result:", process_data(10))
print("Time:", round(perf_counter() - start, 2), "seconds")
