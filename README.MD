# Redis: The Swiss Army Knife of Data Storage

## Solving Real-World Problems with In-Memory Data Structures

---

## Table of Contents

1. [Introduction](#introduction)
2. [Redis Fundamentals](#redis-fundamentals)
3. [Solving Real-World Problems](#solving-real-world-problems)
4. [Advanced Redis Concepts](#advanced-redis-concepts)
5. [Best Practices & Considerations](#best-practices--considerations)
6. [Getting Started](#getting-started)
7. [Conclusion](#conclusion)

---

## Introduction

### What is Redis?

**Redis** (Remote Dictionary Server) is an open-source, in-memory data structure store that can be used as:

- Database
- Cache
- Message broker
- Streaming engine

### Key Characteristics

- **Speed**: Sub-millisecond latency with in-memory storage
- **Versatility**: Multiple data types and use cases
- **Simplicity**: Easy to learn and implement
- **Reliability**: Battle-tested in production environments

### The Performance Promise

```
Traditional Database Query: 50-200ms
Redis Query: 0.1-1ms
Performance Improvement: 50-2000x faster
```

### Common Use Cases Overview

- **Caching**: Accelerate application performance
- **Session Storage**: Manage user sessions at scale
- **Real-time Analytics**: Live dashboards and metrics
- **Message Queuing**: Asynchronous task processing
- **Rate Limiting**: API throttling and abuse prevention

---

## Redis Fundamentals

### Architecture Overview

```
┌─────────────────┐    ┌─────────────────┐
│   Application   │◄──►│  Redis Server   │
│                 │    │                 │
│  ┌───────────┐  │    │  ┌───────────┐  │
│  │  Client   │  │    │  │ In-Memory │  │
│  │ Libraries │  │    │  │   Data    │  │
│  └───────────┘  │    │  └───────────┘  │
└─────────────────┘    └─────────────────┘
                               │
                       ┌───────▼───────┐
                       │  Persistence  │
                       │ (RDB/AOF)     │
                       └───────────────┘
```

#### Key Architectural Features

- **In-memory storage** with optional disk persistence
- **Single-threaded** execution model (eliminates locks)
- **Client-server** architecture with protocol-based communication
- **Atomic operations** on all data types

### Core Data Types

#### 1. Strings

The most basic Redis data type - binary safe strings up to 512MB.

```redis
SET user:1001:name "John Doe"
GET user:1001:name
INCR user:1001:visits
SET session:abc123 "user_data" EX 3600
```

**Use Cases**: Caching, counters, session tokens, feature flags

#### 2. Lists

Ordered collections of strings, implemented as linked lists.

```redis
LPUSH notifications:user:1001 "New message from Alice"
RPUSH task_queue "process_payment:12345"
LRANGE notifications:user:1001 0 9
BRPOP task_queue 30
```

**Use Cases**: Activity feeds, task queues, recent items

#### 3. Sets

Unordered collections of unique strings.

```redis
SADD user:1001:interests "technology" "music" "sports"
SISMEMBER user:1001:interests "technology"
SINTER user:1001:interests user:1002:interests
```

**Use Cases**: Tags, unique visitors, social features (followers, likes)

#### 4. Sorted Sets (ZSets)

Sets ordered by a score value.

```redis
ZADD leaderboard 1500 "player1" 1200 "player2"
ZRANGE leaderboard 0 9 WITHSCORES
ZREVRANK leaderboard "player1"
```

**Use Cases**: Leaderboards, time-series data, priority queues

#### 5. Hashes

Field-value pairs, perfect for representing objects.

```redis
HSET user:1001 name "John Doe" email "john@example.com" age 30
HGET user:1001 email
HINCRBY user:1001 login_count 1
```

**Use Cases**: User profiles, product catalogs, configuration settings

#### 6. Advanced Data Types

- **HyperLogLog**: Cardinality estimation for large datasets
- **Bitmaps**: Bit operations on strings
- **Streams**: Log-like data structure for real-time data

### Persistence Options

#### RDB (Redis Database Backup)

- Point-in-time snapshots
- Compact binary format
- Faster restarts
- Risk of data loss between snapshots

```redis
# Configuration
save 900 1      # Save if at least 1 key changed in 900 seconds
save 300 10     # Save if at least 10 keys changed in 300 seconds
save 60 10000   # Save if at least 10000 keys changed in 60 seconds
```

#### AOF (Append Only File)

- Logs every write operation
- Better durability
- Larger file sizes
- Slower restarts

```redis
# Configuration
appendonly yes
appendfsync everysec  # fsync every second (default)
```

---

## Solving Real-World Problems

### Problem 1: Application Performance (Caching)

#### The Challenge

- Database queries taking 50-200ms
- High server load during peak traffic
- Poor user experience with slow page loads
- Expensive database scaling requirements

#### The Redis Solution: Intelligent Caching

```python
import redis
import json
from datetime import timedelta

redis_client = redis.Redis(host='localhost', port=6379, db=0)

def get_user_profile(user_id):
    # Try cache first
    cache_key = f"user:profile:{user_id}"
    cached_data = redis_client.get(cache_key)
    
    if cached_data:
        return json.loads(cached_data)
    
    # Cache miss - fetch from database
    user_data = database.get_user(user_id)
    
    # Store in cache for 1 hour
    redis_client.setex(
        cache_key, 
        timedelta(hours=1), 
        json.dumps(user_data)
    )
    
    return user_data
```

#### Caching Strategies

**1. Cache-Aside (Lazy Loading)**

```python
def cache_aside_pattern(key):
    data = redis_client.get(key)
    if not data:
        data = fetch_from_database(key)
        redis_client.setex(key, 3600, data)
    return data
```

**2. Write-Through**

```python
def write_through_pattern(key, data):
    # Write to database first
    database.save(key, data)
    # Then update cache
    redis_client.setex(key, 3600, data)
```

**3. Write-Behind (Write-Back)**

```python
def write_behind_pattern(key, data):
    # Update cache immediately
    redis_client.setex(key, 3600, data)
    # Queue database write for later
    redis_client.lpush("write_queue", f"{key}:{data}")
```

#### Results

- **Response time**: 200ms → 5ms (40x improvement)
- **Database load**: Reduced by 80%
- **Server capacity**: Handle 10x more concurrent users
- **Cost savings**: Delayed expensive database scaling

### Problem 2: Session Management at Scale

#### The Challenge

- Stateful applications breaking load balancer efficiency
- Session data lost when servers restart
- Inconsistent user experience across server instances
- Complex sticky session configurations

#### The Redis Solution: Centralized Session Store

```python
import redis
import uuid
import json
from datetime import timedelta

class RedisSessionManager:
    def __init__(self):
        self.redis_client = redis.Redis(host='localhost', port=6379, db=1)
        self.session_timeout = timedelta(hours=24)
    
    def create_session(self, user_id, user_data):
        session_id = str(uuid.uuid4())
        session_data = {
            'user_id': user_id,
            'created_at': datetime.now().isoformat(),
            'user_data': user_data
        }
        
        session_key = f"session:{session_id}"
        self.redis_client.setex(
            session_key,
            self.session_timeout,
            json.dumps(session_data)
        )
        
        return session_id
    
    def get_session(self, session_id):
        session_key = f"session:{session_id}"
        session_data = self.redis_client.get(session_key)
        
        if session_data:
            # Extend session timeout on access
            self.redis_client.expire(session_key, self.session_timeout)
            return json.loads(session_data)
        
        return None
    
    def update_session(self, session_id, new_data):
        session_key = f"session:{session_id}"
        current_data = self.get_session(session_id)
        
        if current_data:
            current_data.update(new_data)
            self.redis_client.setex(
                session_key,
                self.session_timeout,
                json.dumps(current_data)
            )
            return True
        return False
```

#### Session Data Structure Design

```
session:uuid-here
├── user_id: 12345
├── username: "john_doe"
├── permissions: ["read", "write"]
├── preferences: {...}
├── cart_items: [...]
└── last_activity: "2024-01-15T10:30:00Z"
```

#### Benefits

- **Scalability**: Any server can handle any user request
- **High availability**: Session survives server restarts
- **Performance**: Sub-millisecond session retrieval
- **Flexibility**: Easy to implement session sharing across applications

### Problem 3: Real-time Features

#### The Challenge

- Users expect instant notifications and live updates
- Traditional polling creates unnecessary server load
- Complex WebSocket management and scaling
- Synchronizing state across multiple clients

#### Redis Solutions for Real-time Applications

#### A. Pub/Sub for Live Notifications

```python
import redis
import json

# Publisher (notification service)
def send_notification(user_id, notification):
    redis_client = redis.Redis()
    channel = f"notifications:user:{user_id}"
    
    message = json.dumps({
        'type': 'notification',
        'data': notification,
        'timestamp': datetime.now().isoformat()
    })
    
    redis_client.publish(channel, message)

# Subscriber (user's WebSocket connection)
def listen_for_notifications(user_id):
    redis_client = redis.Redis()
    pubsub = redis_client.pubsub()
    channel = f"notifications:user:{user_id}"
    
    pubsub.subscribe(channel)
    
    for message in pubsub.listen():
        if message['type'] == 'message':
            notification_data = json.loads(message['data'])
            # Send to user's WebSocket
            websocket.send(notification_data)
```

#### B. Real-time Leaderboards with Sorted Sets

```python
class GameLeaderboard:
    def __init__(self):
        self.redis_client = redis.Redis()
        self.leaderboard_key = "game:leaderboard"
    
    def update_score(self, player_id, score):
        # Update player's score
        self.redis_client.zadd(self.leaderboard_key, {player_id: score})
        
        # Get player's new rank
        rank = self.redis_client.zrevrank(self.leaderboard_key, player_id)
        
        # Broadcast rank update
        self.broadcast_rank_update(player_id, score, rank + 1)
    
    def get_top_players(self, limit=10):
        return self.redis_client.zrevrange(
            self.leaderboard_key, 
            0, limit - 1, 
            withscores=True
        )
    
    def get_player_rank(self, player_id):
        rank = self.redis_client.zrevrank(self.leaderboard_key, player_id)
        return rank + 1 if rank is not None else None
```

#### C. Activity Feeds with Lists

```python
def add_activity(user_id, activity):
    feed_key = f"feed:user:{user_id}"
    
    # Add new activity to the beginning of the list
    redis_client.lpush(feed_key, json.dumps({
        'activity': activity,
        'timestamp': datetime.now().isoformat()
    }))
    
    # Keep only the latest 100 activities
    redis_client.ltrim(feed_key, 0, 99)
    
    # Notify followers
    followers = get_user_followers(user_id)
    for follower_id in followers:
        redis_client.publish(f"feed:user:{follower_id}", activity)
```

#### Use Case: Live Sports Dashboard

```python
class LiveSportsDashboard:
    def update_match_score(self, match_id, home_score, away_score):
        # Update current score
        match_key = f"match:{match_id}"
        redis_client.hset(match_key, mapping={
            'home_score': home_score,
            'away_score': away_score,
            'last_updated': datetime.now().isoformat()
        })
        
        # Add to timeline
        timeline_key = f"match:{match_id}:timeline"
        redis_client.lpush(timeline_key, json.dumps({
            'event': 'score_update',
            'home_score': home_score,
            'away_score': away_score,
            'timestamp': datetime.now().isoformat()
        }))
        
        # Broadcast to all viewers
        redis_client.publish(f"match:{match_id}", {
            'type': 'score_update',
            'home_score': home_score,
            'away_score': away_score
        })
```

### Problem 4: Rate Limiting & API Protection

#### The Challenge

- Preventing API abuse and ensuring fair usage
- Protecting services from DDoS attacks
- Implementing flexible rate limiting policies
- Tracking usage patterns and quotas

#### Redis Solution: Sliding Window Rate Limiter

```python
import time
import redis
from datetime import datetime, timedelta

class RedisRateLimiter:
    def __init__(self):
        self.redis_client = redis.Redis()
    
    def is_allowed(self, identifier, window_size=3600, max_requests=1000):
        """
        Sliding window rate limiter
        
        Args:
            identifier: User ID, IP address, or API key
            window_size: Time window in seconds (default: 1 hour)
            max_requests: Maximum requests allowed in window
        """
        current_time = time.time()
        pipeline = self.redis_client.pipeline()
        
        # Remove expired entries
        cutoff_time = current_time - window_size
        pipeline.zremrangebyscore(identifier, 0, cutoff_time)
        
        # Count current requests in window
        pipeline.zcard(identifier)
        
        # Add current request
        pipeline.zadd(identifier, {str(current_time): current_time})
        
        # Set expiration for the key
        pipeline.expire(identifier, window_size)
        
        results = pipeline.execute()
        request_count = results[1]
        
        return request_count < max_requests
    
    def get_usage_info(self, identifier, window_size=3600):
        """Get current usage statistics"""
        current_time = time.time()
        cutoff_time = current_time - window_size
        
        # Clean up expired entries and get count
        pipeline = self.redis_client.pipeline()
        pipeline.zremrangebyscore(identifier, 0, cutoff_time)
        pipeline.zcard(identifier)
        
        results = pipeline.execute()
        current_usage = results[1]
        
        # Get oldest request time in current window
        oldest_request = self.redis_client.zrange(identifier, 0, 0, withscores=True)
        window_start = oldest_request[0][1] if oldest_request else current_time
        
        return {
            'current_usage': current_usage,
            'window_start': datetime.fromtimestamp(window_start),
            'window_end': datetime.fromtimestamp(current_time)
        }
```

#### Advanced Rate Limiting Patterns

**1. Token Bucket Algorithm**

```python
def token_bucket_rate_limit(user_id, tokens_per_second=10, bucket_size=100):
    bucket_key = f"bucket:{user_id}"
    current_time = time.time()
    
    # Get current bucket state
    bucket_data = redis_client.hgetall(bucket_key)
    
    if bucket_data:
        last_refill = float(bucket_data.get('last_refill', current_time))
        tokens = float(bucket_data.get('tokens', bucket_size))
    else:
        last_refill = current_time
        tokens = bucket_size
    
    # Calculate tokens to add based on elapsed time
    time_passed = current_time - last_refill
    tokens_to_add = time_passed * tokens_per_second
    tokens = min(bucket_size, tokens + tokens_to_add)
    
    if tokens >= 1:
        tokens -= 1
        
        # Update bucket state
        redis_client.hset(bucket_key, mapping={
            'tokens': tokens,
            'last_refill': current_time
        })
        redis_client.expire(bucket_key, 3600)
        
        return True
    
    return False
```

**2. Distributed Rate Limiting**

```python
def distributed_rate_limit(identifier, window_size, max_requests):
    """Rate limiter that works across multiple application instances"""
    script = """
    local key = KEYS[1]
    local window = tonumber(ARGV[1])
    local limit = tonumber(ARGV[2])
    local current_time = tonumber(ARGV[3])
    
    -- Remove expired entries
    redis.call('ZREMRANGEBYSCORE', key, 0, current_time - window)
    
    -- Get current count
    local current_count = redis.call('ZCARD', key)
    
    if current_count < limit then
        -- Add current request
        redis.call('ZADD', key, current_time, current_time)
        redis.call('EXPIRE', key, window)
        return {1, current_count + 1}
    else
        return {0, current_count}
    end
    """
    
    result = redis_client.eval(
        script, 
        1, 
        identifier, 
        window_size, 
        max_requests, 
        time.time()
    )
    
    return {
        'allowed': bool(result[0]),
        'current_usage': result[1]
    }
```

#### Applications

- **API Throttling**: Protect backend services from overload
- **Feature Usage Tracking**: Monitor and limit premium feature usage
- **Abuse Prevention**: Stop malicious actors from overwhelming systems
- **Fair Usage**: Ensure resources are distributed equitably among users

---

## Advanced Redis Concepts

### Redis Cluster: Horizontal Scaling

#### When to Use Redis Cluster

- Data size exceeds single instance memory
- Need fault tolerance across multiple nodes
- Require write scalability beyond single instance

#### Cluster Architecture

```
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│   Node A    │  │   Node B    │  │   Node C    │
│ Slots:      │  │ Slots:      │  │ Slots:      │
│ 0-5460      │  │ 5461-10922  │  │ 10923-16383 │
└─────────────┘  └─────────────┘  └─────────────┘
       │                 │                 │
   ┌───▼───┐         ┌───▼───┐         ┌───▼───┐
   │Replica│         │Replica│         │Replica│
   │   A   │         │   B   │         │   C   │
   └───────┘         └───────┘         └───────┘
```

#### Cluster Configuration Example

```python
import rediscluster

# Cluster connection
startup_nodes = [
    {"host": "127.0.0.1", "port": "7000"},
    {"host": "127.0.0.1", "port": "7001"},
    {"host": "127.0.0.1", "port": "7002"}
]

redis_cluster = rediscluster.RedisCluster(
    startup_nodes=startup_nodes,
    decode_responses=True,
    skip_full_coverage_check=True
)

# Usage is identical to single instance
redis_cluster.set("key", "value")
redis_cluster.get("key")
```

### Replication and High Availability

#### Master-Replica Setup

```bash
# Master configuration (redis.conf)
port 6379
bind 127.0.0.1

# Replica configuration (redis.conf)
port 6380
bind 127.0.0.1
replicaof 127.0.0.1 6379
```

#### Redis Sentinel for Automatic Failover

```python
import redis.sentinel

# Sentinel configuration
sentinels = [
    ('localhost', 26379),
    ('localhost', 26380),
    ('localhost', 26381)
]

sentinel = redis.sentinel.Sentinel(sentinels)

# Discover master
master = sentinel.master_for('mymaster', socket_timeout=0.1)
slave = sentinel.slave_for('mymaster', socket_timeout=0.1)

# Use master for writes, slave for reads
master.set('key', 'value')
value = slave.get('key')
```

### Memory Optimization Strategies

#### Eviction Policies

```redis
# Configuration options
maxmemory 2gb
maxmemory-policy allkeys-lru

# Available policies:
# noeviction      - Return errors when memory limit is reached
# allkeys-lru     - Remove any key using LRU
# volatile-lru    - Remove keys with expire set using LRU
# allkeys-random  - Remove any key randomly
# volatile-random - Remove keys with expire set randomly
# volatile-ttl    - Remove keys with expire set and shorter TTL
```

#### Data Structure Optimization

```python
# Efficient hash usage for small objects
redis_client.hset("user:1001", mapping={
    "name": "John",
    "email": "john@example.com",
    "age": "30"  # Store numbers as strings to save memory
})

# Use shorter key names in production
# Instead of: "application:user:session:data:12345"
# Use: "app:u:sess:12345"

# Compress large values
import zlib
import json

def store_compressed(key, data):
    json_data = json.dumps(data)
    compressed = zlib.compress(json_data.encode('utf-8'))
    redis_client.set(key, compressed)

def retrieve_compressed(key):
    compressed = redis_client.get(key)
    if compressed:
        json_data = zlib.decompress(compressed).decode('utf-8')
        return json.loads(json_data)
    return None
```

### Lua Scripting for Atomic Operations

#### Complex Atomic Operations

```python
# Lua script for atomic counter with limit
increment_with_limit_script = """
local key = KEYS[1]
local limit = tonumber(ARGV[1])
local increment = tonumber(ARGV[2])

local current = redis.call('GET', key)
current = current and tonumber(current) or 0

if current + increment <= limit then
    local new_value = redis.call('INCRBY', key, increment)
    return new_value
else
    return current
end
"""

# Register and use the script
increment_with_limit = redis_client.register_script(increment_with_limit_script)

# Usage
result = increment_with_limit(keys=['counter:user:1001'], args=[100, 5])
```

#### Conditional Updates

```python
conditional_update_script = """
local key = KEYS[1]
local expected_value = ARGV[1]
local new_value = ARGV[2]

local current_value = redis.call('GET', key)

if current_value == expected_value then
    redis.call('SET', key, new_value)
    return 1
else
    return 0
end
"""
```

---

## Best Practices & Considerations

### Performance Optimization

#### 1. Key Naming Conventions

```python
# Good key naming patterns
user_keys = {
    'profile': 'u:1001:profile',
    'sessions': 'u:1001:sessions',
    'preferences': 'u:1001:prefs',
    'activity_feed': 'u:1001:feed'
}

# Use consistent separators and hierarchies
# Pattern: {namespace}:{type}:{id}:{attribute}
product_key = "shop:product:12345:details"
inventory_key = "shop:inventory:12345:count"
```

#### 2. Pipeline for Bulk Operations

```python
# Instead of multiple round trips
redis_client.set("key1", "value1")
redis_client.set("key2", "value2")
redis_client.set("key3", "value3")

# Use pipeline
pipeline = redis_client.pipeline()
pipeline.set("key1", "value1")
pipeline.set("key2", "value2")
pipeline.set("key3", "value3")
results = pipeline.execute()
```

#### 3. Connection Pooling

```python
import redis

# Configure connection pool
pool = redis.ConnectionPool(
    host='localhost',
    port=6379,
    max_connections=20,
    retry_on_timeout=True
)

redis_client = redis.Redis(connection_pool=pool)
```

#### 4. Efficient Data Access Patterns

```python
# Use SCAN instead of KEYS for large datasets
def get_keys_by_pattern(pattern, count=100):
    keys = []
    cursor = 0
    
    while True:
        cursor, batch = redis_client.scan(
            cursor=cursor, 
            match=pattern, 
            count=count
        )
        keys.extend(batch)
        
        if cursor == 0:
            break
    
    return keys

# Use appropriate data structures
# For membership testing: use SET instead of LIST
# For ranking: use SORTED SET instead of LIST with sorting
# For counters: use STRING with INCR instead of complex structures
```

### Security Considerations

#### 1. Authentication and Authorization

```bash
# redis.conf
requirepass your_strong_password
rename-command FLUSHDB ""
rename-command FLUSHALL ""
rename-command CONFIG "CONFIG_b835e2bb"
```

#### 2. Network Security

```bash
# Bind to specific interfaces
bind 127.0.0.1 10.0.1.100

# Use protected mode
protected-mode yes

# Configure TLS (Redis 6+)
tls-port 6380
tls-cert-file /path/to/redis.crt
tls-key-file /path/to/redis.key
```

#### 3. Data Sensitivity

- Never store sensitive data in plaintext
- Use Redis for session tokens, not session data
- Implement data encryption for sensitive information
- Regular security audits and access reviews

### Monitoring and Maintenance

#### 1. Key Metrics to Track

```python
# Monitoring script example
def get_redis_metrics():
    info = redis_client.info()
    
    metrics = {
        'memory_usage': info['used_memory'],
        'memory_usage_human': info['used_memory_human'],
        'connected_clients': info['connected_clients'],
        'operations_per_second': info['instantaneous_ops_per_sec'],
        'keyspace_hits': info['keyspace_hits'],
        'keyspace_misses': info['keyspace_misses'],
        'hit_rate': info['keyspace_hits'] / (info['keyspace_hits'] + info['keyspace_misses']) * 100
    }
    
    return metrics
```

#### 2. Common Performance Issues and Solutions

**Slow Queries**

```python
# Monitor slow queries
def monitor_slow_queries():
    slow_queries = redis_client.slowlog_get(10)
    for query in slow_queries:
        print(f"Duration: {query['duration']}μs, Command: {query['command']}")
```

**Memory Issues**

```python
# Find memory-intensive keys
def find_large_keys():
    for key in redis_client.scan_iter():
        key_type = redis_client.type(key)
        memory_usage = redis_client.memory_usage(key)
        if memory_usage > 1024 * 1024:  # > 1MB
            print(f"Large key: {key}, Type: {key_type}, Size: {memory_usage} bytes")
```

**Connection Issues**

```python
# Monitor connection health
def check_connection_health():
    try:
        response_time = redis_client.ping()
        connection_info = redis_client.info('clients')
        
        return {
            'ping_successful': True,
            'connected_clients': connection_info['connected_clients'],
            'blocked_clients': connection_info['blocked_clients']
        }
    except redis.ConnectionError:
        return {'ping_successful': False}
```

### When NOT to Use Redis

#### Inappropriate Use Cases

- **Complex relational queries**: Use SQL databases
- **Large datasets that don't fit in memory**: Consider disk-based solutions
- **ACID transaction requirements**: Use traditional RDBMS
- **Long-term archival storage**: Use object storage or data lakes
- **Complex analytics**: Use specialized analytics databases

#### Decision Matrix

```
┌─────────────────────┬──────────────┬──────────────┐
│ Use Case            │ Redis Fit    │ Alternative  │
├─────────────────────┼──────────────┼──────────────┤
│ Session Storage     │ Excellent    │ Database     │
│ Real-time Analytics │ Excellent    │ Elasticsearch│
│ Full-text Search    │ Poor         │ Solr/ES      │
│ Complex Reporting   │ Poor         │ Data Warehouse│
│ File Storage        │ Poor         │ Object Store │
│ Message Queuing     │ Good         │ RabbitMQ     │
└─────────────────────┴──────────────┴──────────────┘
```

---

## Getting Started

### Installation Options

#### 1. Local Development

```bash
# macOS with Homebrew
brew install redis
brew services start redis

# Ubuntu/Debian
sudo apt update
sudo apt install redis-server
sudo systemctl start redis-server

# Docker
docker run -d --name redis -p 6379:6379 redis:7-alpine
```

#### 2. Cloud Options

- **Redis Cloud**: Managed Redis service
- **AWS ElastiCache**: Amazon's managed Redis
- **Google Cloud Memorystore**: Google's managed Redis
- **Azure Cache for Redis**: Microsoft's managed Redis

#### 3. Configuration for Development

```bash
# Basic redis.conf for development
port 6379
bind 127.0.0.1
save 900 1
save 300 10
save 60 10000
maxmemory 256mb
maxmemory-policy allkeys-lru
```

### Popular Client Libraries

#### Python

```python
# redis-py - Most popular Python client
pip install redis

import redis
r = redis.Redis(host='