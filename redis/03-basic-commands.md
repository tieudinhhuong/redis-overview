# Basic Redis Commands and Data Types

Redis supports several core data types and simple commands to interact with them.

## Strings
```sh
SET key value
GET key
```

## Lists
```sh
LPUSH mylist value1 value2
LRANGE mylist 0 -1
```

## Sets
```sh
SADD myset value1 value2
SMEMBERS myset
```

## Hashes
```sh
HSET user:1 name "Alice" age 30
HGETALL user:1
```

## Sorted Sets
```sh
ZADD leaderboard 100 "player1"
ZRANGE leaderboard 0 -1 WITHSCORES
```

These commands cover the most common operations in Redis.
