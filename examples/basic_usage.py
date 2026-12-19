import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pycache.decorators import cache

@cache()
def add(a, b):
    print("Computing...")
    return a + b

print(add(10, 20))
print(add(10, 20))
print(add(5, 15))