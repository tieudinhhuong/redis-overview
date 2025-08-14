# 4. Caching Strategies

## 4.1 Cache-Aside (Lazy Loading)
- **How it works**: Application checks cache first, loads from DB on miss, then updates cache.
- **Pros**: Simple, flexible, avoids stale data.
- **Cons**: Possible cache stampede on heavy load.

## 4.2 Write-Through
- **How it works**: Writes go to cache and database simultaneously.
- **Pros**: Cache always up-to-date.
- **Cons**: Write latency increases, risk of inconsistency if one write fails.

## 4.3 Write-Behind (Write-Back)
- **How it works**: Writes go to cache first, then asynchronously to database.
- **Pros**: Fast writes, reduced DB load.
- **Cons**: Risk of data loss if cache fails before DB update.

## 4.4 Read-Through
- **How it works**: Application always reads from cache; cache loads from DB on miss.
- **Pros**: Transparent to application.
- **Cons**: More complex cache logic.

## 4.5 Refresh-Ahead
- **How it works**: Cache proactively refreshes data before it expires.
- **Pros**: Reduces cache misses.
- **Cons**: May refresh unused data.

