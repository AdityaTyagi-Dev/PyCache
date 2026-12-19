import unittest
from pycache.cache import Cache
from pycache.decorators import cache
import time

count = 0

def dummy():
    pass

@cache()
def add(a, b):
    global count
    count += 1
    return a + b

@cache()
def multiply(a, b):
    global count
    count += 1
    return a * b

@cache()
def addition(a, b):
    global count
    count += 1
    return a + b

@cache()
def greet(name, message="Hello"):
    global count
    count += 1
    return f"{message} {name}"

class TestCache(unittest.TestCase):
    def setUp(self):
        self.demo_cache = Cache(dummy, capacity=3)

    def test_set_and_get(self):
        self.demo_cache.set("name", "XYZ", ttl=10)
        result = self.demo_cache.get("name")
        self.assertEqual(result, "XYZ")

    def test_missing_key(self):
        self.demo_cache.set((1, 2), 3, ttl=5)
        result = self.demo_cache.get((1, 3))
        self.assertEqual(result, self.demo_cache._MISSING)

    def test_expired_key(self):
        self.demo_cache.set("Hello", "Bye", ttl=0.1)
        time.sleep(0.2)
        result = self.demo_cache.get("Hello")
        self.assertEqual(result, self.demo_cache._MISSING)

    def test_lru_eviction(self):
        self.demo_cache.set("A", "a", ttl=5)
        self.demo_cache.set("B", "b", ttl=5)
        self.demo_cache.set("C", "c", ttl=5)
        self.demo_cache.get("A")
        self.demo_cache.set("D", "d", ttl=5)
        result_a = self.demo_cache.get("A")
        result_b = self.demo_cache.get("B")
        result_c = self.demo_cache.get("C")
        result_d = self.demo_cache.get("D")
        self.assertEqual(result_a, "a")
        self.assertEqual(result_b, self.demo_cache._MISSING)
        self.assertEqual(result_c, "c")
        self.assertEqual(result_d, "d")

    def test_clear(self):
        self.demo_cache.set("B", "b", ttl=5)
        self.demo_cache.set("C", "c", ttl=5)
        self.demo_cache.clear()
        result_c = self.demo_cache.get("C")
        result_b = self.demo_cache.get("B")
        self.assertEqual(result_c, self.demo_cache._MISSING)
        self.assertEqual(result_b, self.demo_cache._MISSING)

    def test_decorators(self):
        global count
        count = 0

        result1 = add(5, 10)
        result2 = add(5, 10)

        self.assertEqual(result1, result2)
        self.assertEqual(result1, 15)
        self.assertEqual(count, 1)

    def test_different_arguments(self):
        global count
        count = 0

        result1 = multiply(5, 10)
        result2 = multiply(5, 20)

        self.assertEqual(result1, 50)
        self.assertEqual(result2, 100)
        self.assertEqual(count, 2)

    def test_keyword_arguments(self):
        global count
        count = 0

        result1 = addition(a=5, b=15)
        result2 = addition(b=15, a=5)

        self.assertEqual(result1, result2)
        self.assertEqual(result1, 20)
        self.assertEqual(count, 1)

    def test_default_arguments(self):
        global count
        count = 0

        result1 = greet("XYZ")
        result2 = greet("XYZ", "Hello")

        self.assertEqual(result1, result2)
        self.assertEqual(result2, "Hello XYZ")
        self.assertEqual(count, 1)


if __name__ == "__main__":
    unittest.main()