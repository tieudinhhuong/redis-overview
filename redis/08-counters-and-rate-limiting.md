# Counters and Rate Limiting with Redis

## Overview
Redis excels at atomic increment and decrement operations, making it ideal for implementing counters and rate limiting in high-concurrency environments.

## Common Use Cases
- Page view counters
- API usage tracking
- Like/upvote counters
- Rate limiting for users or IPs

## How Redis Solves the Problem
- Atomic operations (`INCR`, `DECR`, `INCRBY`, etc.) ensure accuracy even with many concurrent clients.
- Expiry (`EXPIRE`) can be used to reset counters after a time window.

## Implementation Example: API Rate Limiting
```python
# Allow max 100 requests per user per hour
key = f"rate_limit:user:{user_id}:{current_hour}"
count = redis_client.incr(key)
if count == 1:
    redis_client.expire(key, 3600)  # Set expiry for 1 hour
if count > 100:
    return "Rate limit exceeded"
```

## Best Practices
- Use meaningful, time-based keys for counters
- Set expiry to avoid unbounded growth
- Use Lua scripts for more complex atomic operations

Redis's speed and atomicity make it a top choice for real-time counting and rate limiting.
