# 2. When to Use Cache

- **High Read Frequency**: Data is read much more often than it is written.
  - *Example*: Product catalog in an e-commerce site. Products are viewed thousands of times but updated rarely.
  - *Code (Node.js)*:
    ```js
    // Pseudocode for cache-aside
    if (cache.has(productId)) {
      return cache.get(productId);
    } else {
      const product = db.query(productId);
      cache.set(productId, product);
      return product;
    }
    ```

- **Expensive Computations**: Results of complex calculations or queries can be reused.
  - *Example*: Aggregated analytics, report generation, or image processing results.
  - *Code (Python)*:
    ```python
    def get_report(params):
        key = str(params)
        if key in cache:
            return cache[key]
        result = generate_report(params)
        cache[key] = result
        return result
    ```

- **Slow Data Sources**: Backend systems (databases, APIs) are slow or rate-limited.
  - *Example*: Caching third-party API responses to avoid hitting rate limits.

- **Session Management**: Store user sessions for quick retrieval.
  - *Example*: Using Redis to store user sessions in a web application.

- **Real-Time Features**: Live dashboards, leaderboards, notifications.
  - *Example*: Caching leaderboard scores for a game to avoid recalculating on every request.

- **Rate Limiting**: Track and limit API usage efficiently.
  - *Example*: Store request counters in cache to quickly check and enforce limits.

## Architecture Example

```
+--------+      +--------+      +-------------+
| Client | <--> | Cache  | <--> | Database/API|
+--------+      +--------+      +-------------+
```

- The client requests data from the cache first. If not found, the backend is queried and the result is cached.
