# 7. Common Pitfalls

- **Cache Stampede**: Many requests for the same missing key overwhelm the backend.
- **Stale Data**: Outdated information served from cache.
- **Over-Caching**: Caching data that is rarely accessed or changes too often.
- **Under-Caching**: Not caching data that could benefit from it.
- **Memory Leaks**: Not evicting old or unused cache entries.

