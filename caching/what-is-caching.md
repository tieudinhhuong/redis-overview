# 1. What is Caching?

Caching is a technique used to temporarily store frequently accessed or expensive-to-compute data in a fast storage layer (such as memory) to improve application performance and reduce load on backend systems.

- **Definition**: Caching is the process of storing frequently accessed data in a fast storage layer to reduce access time and backend load.
- **Purpose**: Improve performance, reduce latency, and decrease load on primary data sources.

## Why Use Caching?
- Reduce response times for users.
- Lower costs by reducing backend/database load.
- Improve scalability and handle more concurrent users.

## Simple Code Example (Python)
```python
cache = {}
def get_data(key):
    if key in cache:
        return cache[key]  # Return cached value
    value = expensive_db_query(key)
    cache[key] = value    # Store in cache
    return value
```

## Basic Caching Architecture

```
+----------+      +--------+      +-------------+
|  Client  | <--> | Cache  | <--> | Data Source |
+----------+      +--------+      +-------------+
```
- The client requests data from the cache first.
- If the cache misses, the data source (e.g., database) is queried, and the result is stored in the cache for future requests.

## More Examples
- Web browsers cache static assets (images, CSS, JS) to speed up page loads.
- Content Delivery Networks (CDNs) cache files at edge locations for faster delivery.
- Applications cache API responses to avoid repeated expensive computations.
