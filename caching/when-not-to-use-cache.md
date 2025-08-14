# 3. When NOT to Use Cache

- **Highly Volatile Data**: Data changes very frequently and must always be up-to-date.
- **Strong Consistency Required**: Applications needing strict ACID guarantees.
- **Large Datasets**: Data that cannot fit in memory or is rarely accessed.
- **Write-Heavy Workloads**: More writes than reads, making cache less effective.
- **Sensitive Data**: Storing unencrypted sensitive information in cache.

