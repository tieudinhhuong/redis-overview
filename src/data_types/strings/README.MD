# Redis Strings

## Introduction

Strings are the most basic data type in Redis. A string value in Redis is a sequence of bytes, up to 512 megabytes in length. Strings can contain any kind of data, such as text, serialized objects, or even binary data like images.

## Characteristics
- **Simple and versatile:** Strings are used for storing text, numbers, or binary data.
- **Efficient:** Operations on strings are fast and atomic.
- **Flexible:** Strings can be used for counters, caching, session storage, and more.

## Common Operations

| Command      | Description                        |
|--------------|------------------------------------|
| SET key val  | Set the value of a key             |
| GET key      | Get the value of a key             |
| APPEND key v | Append a value to a key            |
| INCR key     | Increment the integer value        |
| DECR key     | Decrement the integer value        |
| DEL key      | Delete a key                       |

## Usage Examples

Below are some common string operations in Redis, demonstrated using Python and the `redis` library. See [`string.py`](float-key.py) for runnable code examples.

```python
import redis

# Connect to Redis (default localhost:6379)
r = redis.Redis()

# Set a string value
r.set('greeting', 'Hello, Redis!')

# Get a string value
value = r.get('greeting')
print(value.decode())  # Output: Hello, Redis!

# Append to a string
r.append('greeting', ' Welcome!')
print(r.get('greeting').decode())  # Output: Hello, Redis! Welcome!

# Increment a numeric string
r.set('counter', 10)
r.incr('counter')
print(r.get('counter'))  # Output: b'11'

# Delete a string key
r.delete('greeting')
```

## Use Cases
- **Counters and statistics**: Use `INCR`/`DECR` for atomic counters. API rate limit
- **Session storage**: Store user session data as strings.
- **Caching**: Cache serialized objects or API responses.

## Further Reading
- [Redis Strings Documentation](https://redis.io/docs/data-types/strings/)

For more examples, see [`string.py`](float-key.py).

