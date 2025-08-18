import redis

# Connect to Redis (default: localhost:6379)
r = redis.Redis()

# APPEND: Add text to the end of a string value
r.set('string-key', 'Hello')
r.append('string-key', ', World!')  # string-key now contains 'Hello, World!'
print('APPEND:', r.get('string-key'))

# GETRANGE: Get a substring of the string (start, end)
# Get characters from index 7 to 11 (should be 'World')
print('GETRANGE:', r.getrange('string-key', 7, 11))

# SETRANGE: Overwrite part of the string starting at a given offset
# Replace characters at index 7 with 'Redis' (should become 'Hello, Redis!')
r.setrange('string-key', 7, 'Redis!')
print('SETRANGE:', r.get('string-key'))

# GETBIT: Get the bit value at a specific offset
# For ASCII 'H' (72), the first bit is 0
print('GETBIT:', r.getbit('string-key', 0))

# SETBIT: Set the bit value at a specific offset
# Set the first bit to 1 (changes 'H' to 'h')
r.setbit('string-key', 0, 1)
print('SETBIT:', r.get('string-key'))

# BITCOUNT: Count the number of set bits (1s) in the string
print('BITCOUNT:', r.bitcount('string-key'))

# BITOP: Perform bitwise operations between strings
r.set('key1', 'foo')
r.set('key2', 'bar')
r.bitop('AND', 'dest_and', 'key1', 'key2')
print('BITOP AND:', r.get('dest_and'))
r.bitop('OR', 'dest_or', 'key1', 'key2')
print('BITOP OR:', r.get('dest_or'))
r.bitop('XOR', 'dest_xor', 'key1', 'key2')
print('BITOP XOR:', r.get('dest_xor'))
r.bitop('NOT', 'dest_not', 'key1')
print('BITOP NOT:', r.get('dest_not'))

