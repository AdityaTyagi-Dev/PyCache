from functools import wraps
from pycache.cache import Cache
from math import isfinite

class InvalidTTL(Exception):
    pass

class InvalidMaxSize(Exception):
    pass

    
def cache(ttl = 10, maxsize = 128):
    if type(ttl) not in (int, float):
        raise InvalidTTL("TTL must be of numeric data type")

    if not isfinite(ttl) or ttl < 0:
        raise InvalidTTL("TTL must be non-negative and finite")
    
    if type(maxsize) != int:
        raise InvalidMaxSize("Maxsize must be of integer data type")

    if maxsize < 0:
        raise InvalidMaxSize("Maxsize must be non-negative and finite")


    def make_cache(func):

        cache = Cache(func, maxsize)

        @wraps(func)
        def wrapper(*args, **kwargs):
            key = cache.make_key(args, kwargs)
            value = cache.get(key)
            if value is not cache._MISSING:
                return value
            value = func(*args, **kwargs)
            cache.set(key, value, ttl)
            return value

        return wrapper
    return make_cache