# Data Model: Singleton Pattern Demonstration Project

**Feature**: Singleton Pattern Demonstration Project
**Date**: 2025-10-25
**Purpose**: Define data structures, entities, and their relationships for the singleton demonstration

## Overview

This is primarily a code demonstration project rather than a data-driven application. However, several entities are needed to demonstrate practical singleton applications, particularly for the database manager and configuration manager examples.

## Core Singleton Classes (Design Pattern Implementations)

### 1. BasicSingleton

**Purpose**: Demonstrate classic singleton pattern using `__new__` method

**Attributes**:
- `_instance: BasicSingleton | None` (class variable) - Stores the single instance
- `created_at: datetime` - Timestamp when instance was created
- `access_count: int` - Counter tracking how many times getInstance was called

**Key Methods**:
- `__new__(cls) -> BasicSingleton` - Controls instance creation
- `get_instance() -> BasicSingleton` (class method) - Provides access to singleton
- `reset_instance()` - Testing utility to reset singleton state

**Behavior**:
- First call creates instance
- Subsequent calls return existing instance
- NOT thread-safe

**Validation Rules**:
- Only one instance can exist at runtime
- `_instance` is None until first instantiation

---

### 2. ThreadSafeSingleton

**Purpose**: Demonstrate production-ready thread-safe singleton

**Attributes**:
- `_instance: ThreadSafeSingleton | None` (class variable) - Single instance
- `_lock: threading.Lock` (class variable) - Thread synchronization lock
- `created_at: datetime` - Creation timestamp
- `access_count: int` - Access counter
- `thread_access_log: list[tuple[int, datetime]]` - Log of (thread_id, access_time)

**Key Methods**:
- `__new__(cls) -> ThreadSafeSingleton` - Thread-safe instance creation with double-checked locking
- `get_instance() -> ThreadSafeSingleton` (class method) - Thread-safe access
- `log_access()` - Records thread ID and timestamp
- `get_access_statistics() -> dict` - Returns access patterns by thread

**Behavior**:
- Uses lock to prevent race conditions
- Double-checked locking for performance
- Logs all access for demonstration purposes

**Validation Rules**:
- Only one instance exists even with concurrent access
- Thread access log maintains chronological order
- Lock must be acquired before instance creation check

---

### 3. MetaclassSingleton (Metaclass)

**Purpose**: Demonstrate metaclass-based singleton pattern

**Type**: Metaclass (inherits from `type`)

**Attributes**:
- `_instances: dict[type, object]` (class variable) - Maps class to its singleton instance
- `_lock: threading.Lock` (class variable) - Thread safety lock

**Key Methods**:
- `__call__(cls, *args, **kwargs) -> object` - Controls class instantiation
- Overrides default class instantiation behavior

**Behavior**:
- Any class using `metaclass=MetaclassSingleton` automatically becomes a singleton
- Thread-safe by default
- Reusable across multiple singleton classes

**Usage Pattern**:
```python
class MyClass(metaclass=MetaclassSingleton):
    pass
```

---

## Practical Application Entities

### 4. DatabaseManager

**Purpose**: Singleton managing SQLite database connections

**Attributes**:
- `_instance: DatabaseManager | None` (class variable)
- `_lock: threading.Lock` (class variable)
- `db_path: str` - Path to SQLite database file
- `connection: sqlite3.Connection` - Active database connection
- `connection_count: int` - Number of times connection was requested
- `query_log: list[str]` - Log of executed queries (for demonstration)

**Key Methods**:
- `get_instance(db_path: str = "Database/singleton_demo.db") -> DatabaseManager`
- `execute_query(query: str, params: tuple = ()) -> list[dict]`
- `execute_update(query: str, params: tuple = ()) -> int` - Returns affected rows
- `close_connection()` - Clean up connection
- `get_statistics() -> dict` - Connection and query statistics

**Behavior**:
- Creates single database connection for entire application
- Reuses connection across all calls
- Logs queries for educational purposes
- Handles connection errors gracefully

**Validation Rules**:
- Only one connection instance exists
- Connection must be established before queries
- Must validate db_path exists
- Query log has maximum size (e.g., 100 entries) to prevent memory issues

---

### 5. ConfigManager

**Purpose**: Singleton for application configuration management

**Attributes**:
- `_instance: ConfigManager | None` (class variable)
- `_lock: threading.Lock` (class variable)
- `config_data: dict[str, any]` - Configuration key-value pairs
- `config_source: str` - Source of configuration (file path or "database")
- `load_timestamp: datetime` - When configuration was loaded
- `access_count: int` - Number of configuration accesses

**Key Methods**:
- `get_instance(source: str = "database") -> ConfigManager`
- `load_config()` - Loads configuration from source
- `get(key: str, default: any = None) -> any` - Get configuration value
- `set(key: str, value: any)` - Update configuration (in-memory only)
- `reload()` - Reload configuration from source
- `get_all() -> dict` - Get all configuration

**Behavior**:
- Loads configuration once on first access
- Caches in memory for fast access
- Demonstrates performance benefit of singleton pattern
- Can reload if configuration changes

**Validation Rules**:
- Configuration loaded only once unless explicitly reloaded
- Keys must be strings
- Values can be any JSON-serializable type

---

## Database Schema

### Table: app_settings

**Purpose**: Store application configuration in database

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| key | TEXT | PRIMARY KEY | Configuration key (e.g., "app_name", "max_connections") |
| value | TEXT | NOT NULL | Configuration value (stored as string, parsed by ConfigManager) |
| description | TEXT | | Human-readable description of setting |
| updated_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Last update time |

**Sample Data**:
```sql
INSERT INTO app_settings (key, value, description) VALUES
  ('app_name', 'Singleton Pattern Demo', 'Application name'),
  ('max_threads', '10', 'Maximum concurrent threads for demonstrations'),
  ('log_level', 'INFO', 'Logging level'),
  ('demo_mode', 'true', 'Enable demonstration features');
```

---

### Table: users

**Purpose**: Sample data table for database operations demonstration

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY AUTOINCREMENT | Unique user ID |
| name | TEXT | NOT NULL | User full name |
| email | TEXT | UNIQUE NOT NULL | User email address |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Account creation time |

**Sample Data**:
```sql
INSERT INTO users (name, email) VALUES
  ('Alice Johnson', 'alice@example.com'),
  ('Bob Smith', 'bob@example.com'),
  ('Charlie Brown', 'charlie@example.com');
```

---

### Table: access_log

**Purpose**: Demonstrate singleton tracking database operations

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY AUTOINCREMENT | Log entry ID |
| operation | TEXT | NOT NULL | Type of operation (SELECT, INSERT, UPDATE, DELETE) |
| table_name | TEXT | NOT NULL | Table accessed |
| timestamp | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | When operation occurred |
| thread_id | INTEGER | | Thread ID that performed operation |

**Purpose**: Show how singleton database manager tracks all operations

---

## Demonstration Data Structures

### Thread Access Record

**Purpose**: Track multi-threaded singleton access for demonstration

**Structure**:
```python
{
    "thread_id": int,
    "timestamp": datetime,
    "instance_id": int,  # id(instance)
    "operation": str,    # "get_instance", "access_data", etc.
}
```

---

### Singleton Statistics

**Purpose**: Aggregated statistics for demonstration output

**Structure**:
```python
{
    "total_accesses": int,
    "unique_threads": int,
    "first_access": datetime,
    "last_access": datetime,
    "instance_id": int,
    "thread_breakdown": {
        thread_id: access_count
    }
}
```

---

## Entity Relationships

```
MetaclassSingleton (metaclass)
    └─> can be used by any class to make it singleton

BasicSingleton, ThreadSafeSingleton, MetaclassSingleton
    └─> Pattern demonstration classes (standalone)

DatabaseManager (singleton)
    └─> manages connection to SQLite database
    └─> accesses: app_settings, users, access_log tables

ConfigManager (singleton)
    └─> loads configuration from DatabaseManager
    └─> reads: app_settings table

Demo Scripts
    └─> use BasicSingleton, ThreadSafeSingleton
    └─> use DatabaseManager to show practical application
    └─> use ConfigManager to show caching benefit
```

---

## State Transitions

### Singleton Lifecycle

```
[Not Created]
    ↓ first get_instance() call
[Creating] - acquiring lock (thread-safe versions)
    ↓ instance creation
[Created] - instance stored in class variable
    ↓ subsequent get_instance() calls
[Reused] - return existing instance
    ↓ (optional) reset_instance() for testing
[Not Created]
```

### DatabaseManager Connection States

```
[No Connection]
    ↓ get_instance() + connection request
[Connecting]
    ↓ sqlite3.connect()
[Connected] - connection active and reused
    ↓ queries execute
[Connected] - same state maintained
    ↓ close_connection()
[No Connection]
```

---

## Validation Rules Summary

### Pattern Integrity Rules
1. **Single Instance**: Only one instance of each singleton class exists at runtime
2. **Identity Consistency**: `id(instance1) == id(instance2)` for any two references
3. **Thread Safety**: Thread-safe implementations must handle concurrent access correctly

### Data Integrity Rules
1. **Database Connection**: Only one active connection to SQLite database
2. **Configuration Consistency**: All parts of application see same configuration values
3. **Access Logging**: Thread access logs maintain chronological order

### Educational Demonstration Rules
1. **Observable Behavior**: Each demonstration must produce clear, visible output
2. **Comparative Examples**: Show both working and problematic implementations
3. **Statistical Tracking**: Demonstrate singleton behavior through access counts and thread logs

---

## Non-Functional Requirements

### Performance
- Singleton instance creation: < 1ms
- Configuration access (cached): < 0.1ms
- Database query via manager: < 10ms for simple queries

### Memory
- Each singleton instance: < 1KB
- Configuration cache: < 100KB
- Query log: Maximum 100 entries (ring buffer)

### Thread Safety
- No race conditions under concurrent access
- Lock contention minimized with double-checked locking
- Maximum 100 concurrent threads supported in demonstrations

---

**Status**: ✓ Data Model Complete - Ready for contract definition
