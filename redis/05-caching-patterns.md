# Caching Patterns with Redis

Redis is commonly used for caching. Here are some basic caching strategies:

## 1. Cache-Aside (Lazy Loading)
The application checks the cache before querying the database. If the data is not in the cache, it fetches from the database and stores it in Redis.

```python
def cache_aside(key):
    data = redis_client.get(key)
    if not data:
        data = fetch_from_db(key)
        redis_client.setex(key, 3600, data)
    return data
```

## 2. Write-Through
Data is written to the cache and the database at the same time.

```python
def write_through(key, data):
    database.save(key, data)
    redis_client.setex(key, 3600, data)
```

## 3. Write-Behind (Write-Back)
Data is written to the cache first, and the database is updated asynchronously.

```python
def write_behind(key, data):
    redis_client.setex(key, 3600, data)
    # Queue database write for later
    redis_client.lpush("write_queue", f"{key}:{data}")
```

These patterns help balance performance and data consistency.
