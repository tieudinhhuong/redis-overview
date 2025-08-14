# Redis Best Practices and Limitations

## Best Practices
- Use expiration (TTL) for cache and session keys
- Monitor memory usage and set maxmemory policies
- Use appropriate data types for your use case
- Backup data if persistence is required
- Secure Redis with authentication and network rules

## Limitations
- Data is lost if the server crashes and persistence is disabled
- Not suitable for very large datasets that exceed available memory
- Advanced features (clustering, scripting) require extra setup and are not covered here

Stick to the basics for most use cases, and consult the official documentation for advanced scenarios.
