import redis

# Connect to Redis (default: localhost:6379)
r = redis.Redis()

# Get the current value of 'int-key' (returns None if not set)
print(r.get('int-key'))

# Increment the value of 'int-key' by 1 (creates key if it doesn't exist)
print(r.incr('int-key'))

# Increment the value of 'int-key' by 10. Value is now 11
print(r.incrby('int-key', 10))

# Decrement the value of 'int-key' by 1. Value is now 10
print(r.decr('int-key'))

# Decrement the value of 'int-key' by 5. Value is now 5
print(r.decrby('int-key', 5))

# Get the current value of 'int-key' after operations. Print 5
print(r.get('int-key'))

# Set the value of 'int-key' to 100
print(r.set('int-key', 100))

# Increment the value of 'int-key' by 1 (should now be 101)
print(r.incr('int-key'))