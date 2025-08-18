import redis

# Connect to Redis (default: localhost:6379)
r = redis.Redis()

# Get the current value of 'float-key' (returns None if not set)
print(r.get('float-key'))

# Set the value of 'float-key' to 1.5
print(r.set('float-key', 1.5))

# Increment the value of 'float-key' by 0.5 (creates key if it doesn't exist)
print(r.incrbyfloat('float-key', 0.5))  # Value is now 2.0

# Increment the value of 'float-key' by 10.25
print(r.incrbyfloat('float-key', 10.25))  # Value is now 12.25

# Decrement the value of 'float-key' by 2.25 (use negative increment)
print(r.incrbyfloat('float-key', -2.25))  # Value is now 10.0

# Get the current value of 'float-key' after operations. Print 10.0
print(r.get('float-key'))

# Set the value of 'float-key' to 100.5
print(r.set('float-key', 100.5))

# Increment the value of 'float-key' by 1.5 (should now be 102.0)
print(r.incrbyfloat('float-key', 1.5))

# Demonstrate getting the final value of 'float-key'
print(r.get('float-key'))
