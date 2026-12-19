import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pycache.decorators import cache

@cache(ttl=5)
def calculate_square(number):
    print("Calculating square...")
    return number ** 2

@cache(ttl=30, maxsize=50)
def multiply(a, b):
    print("Multiplying...")
    return a * b

print(calculate_square(5))
print(calculate_square(5))

print(multiply(4, 5))
print(multiply(4, 5))