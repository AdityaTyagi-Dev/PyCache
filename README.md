# PyCache

### Cache smarter. Compute less.

PyCache is a lightweight Python caching library designed to avoid unnecessary function executions by storing previously computed results.

When a function is called repeatedly with the same arguments, PyCache can return previously stored result instead of executing the function again.

It provides a simple decorator-based interface with configurable expiration and cache capacity.

## Features

- **Function caching:** Store and reuse previously computed results
- **TTL expiration:** Automatically treat cached entries as expired after a configurable time.
- **LRU eviction:** Remove the least recently used entry when the cache reaches its capacity.
- **Argument normalization:** Support positional and keyword arguments.
- **Lihtweight:** Built using Python's standard library, without external dependencies.

## Installation

Clone the repository:

```bash
git clone https://github.com/AdityaTyagi-Dev/PyCache.git
cd PyCache
```

## Quick Start

Import the caching decorator:

```python
from pycache.decorators import cache

@cache()
def calculate(a, b):
    print("Computing...")
    return a + b

print(calculate(10, 20))
print(calculate(10, 20))
```

Output:

```
Computing...
30
30
```

The function executes only on the first call. The second call retrieves the cached result.

## Configuration

PyCache supports two configurable parameters:

| Parameter | Default | Description |
|-----------|---------|-------------|
| ttl | 10 seconds | Time after which a cached entry expires |
| maxsize | 128 | Maximum number of entries stored in the cache |

Example:

```python
@cache(ttl=30, maxsize=256)
def calculate(a, b):
    return a * b
```

## How It Works

1. **Argument Normalization**

Function arguments are normalized using Python's `inspect.signature()` mechanism.

This allows equivalent calls to share the same cache key, regardless of whether arguments are supplied positionally or by keyword.

2. **TTL Expiration**

Each cached entry stores its value, creation timestamp and TTL

PyCache uses `time.monotonic()` to measure elapsed time and checks expiration when an entry is accessed.

Expired entries are removed lazily rather than through a background cleanup process.

3. **LRU Eviction**

PyCache uses `collections.OrderedDict` to maintain entry usage order.

When the cache reaches its maximum capacity, the least recently used entry is evicted to make room for a new entry.

## Project Structure

```
PyCache/
├── pycache/
│   ├── __init__.py
│   ├── cache.py
│   └── decorators.py
├── tests/
│   └── test_cache.py
├── examples/
│   ├── basic_usage.py
│   ├── custom_configuration.py
│   └── caching_expensive_function.py
├── README.md
├── .gitignore
└── LICENSE
```

## Running Tests

PyCache uses Python's built-in unittest framework.

Run the test suite from teh project root:

```bash
python -m unittest discover -s tests -v
```

## Running Examples

Run from the project root:

```bash
python examples/basic_usage.py
python examples/custom_configuration.py
python examples/caching_expensive_function.py
```

## Limitations

- Cache storage is in memory and is not persistent
- Expiration is checked lazily when entries are accessed.
- Thread safety and concurrent access support are not currently provided.
- Each decorated function maintains its own cache

## Contributing

Contributing, suggestions and bug reports are welcome.

If you find an issue or have an idea for improvement, feel free to open an issue or submit a pull request.

## License

See the repository's LICENSE file for licensiing information.