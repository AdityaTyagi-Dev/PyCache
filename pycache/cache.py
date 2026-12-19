import inspect
from time import monotonic
from collections import OrderedDict

class Cache:

    def __init__(self, func, capacity):
        self.storage = OrderedDict()
        self._MISSING = object()
        self.signature = inspect.signature(func)
        self.capacity = capacity
        
    def set(self, key, value, ttl):
        self.storage[key] = (value, monotonic(), ttl)
        if len(self.storage) > self.capacity:
            self.storage.popitem(last=False)

    def get(self, key):
        value, timestamp, ttl = self.storage.get(key, (self._MISSING, -1, 0))
        if timestamp + ttl <= monotonic():
            if value is not self._MISSING:
                del self.storage[key]
            return self._MISSING
        self.storage.move_to_end(key)
        return value

    def clear(self):
        self.storage.clear()

    def make_key(self, args, kwargs):
        bound = self.signature.bind(*args, **kwargs)
        bound.apply_defaults()
        return tuple(bound.arguments.items())