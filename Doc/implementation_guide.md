# Singleton Pattern - Implementation Guide

## Overview

This guide provides step-by-step walkthroughs of all singleton implementations in this project.

## Implementations

### 1. Basic Singleton (`basic_singleton.py`)

**File**: `Source/singletons/basic_singleton.py`

**Approach**: Override `__new__` method

**Thread-Safe**: ❌ NO

**Key Code**:
```python
class BasicSingleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            # Initialize attributes here
        return cls._instance
```

**How It Works**:
1. `__new__` is called before `__init__` to create instance
2. Check if `_instance` already exists
3. If not, create new instance using `super().__new__()`
4. Store and return instance

**When to Use**: Single-threaded applications, educational purposes

---

### 2. Thread-Safe Singleton (`thread_safe_singleton.py`)

**File**: `Source/singletons/thread_safe_singleton.py`

**Approach**: Double-checked locking pattern

**Thread-Safe**: ✅ YES

**Key Code**:
```python
class ThreadSafeSingleton:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:  # First check (no lock)
            with cls._lock:  # Acquire lock
                if cls._instance is None:  # Second check (with lock)
                    cls._instance = super().__new__(cls)
        return cls._instance
```

**How It Works**:
1. First check: Fast path when instance exists (no lock overhead)
2. Acquire lock: Only when instance doesn't exist
3. Second check: Prevent race condition (another thread may have created instance)
4. Create instance safely

**When to Use**: Production applications, multi-threaded environments

---

### 3. Metaclass Singleton (`metaclass_singleton.py`)

**File**: `Source/singletons/metaclass_singleton.py`

**Approach**: Custom metaclass

**Thread-Safe**: ✅ YES

**Key Code**:
```python
class MetaclassSingleton(type):
    _instances = {}
    _lock = threading.Lock()

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            with cls._lock:
                if cls not in cls._instances:
                    instance = super().__call__(*args, **kwargs)
                    cls._instances[cls] = instance
        return cls._instances[cls]

# Usage
class MyClass(metaclass=MetaclassSingleton):
    pass
```

**How It Works**:
1. Metaclass controls class instantiation
2. `__call__` is invoked when you call `MyClass()`
3. Stores instances in dictionary (one per class)
4. Thread-safe with double-checked locking

**When to Use**: Multiple singleton classes, advanced Python projects

---

### 4. Module-Level Singleton (`logger.py`)

**File**: `Source/utils/logger.py`

**Approach**: Module-level variable

**Thread-Safe**: ✅ YES (Python module loading is thread-safe)

**Key Code**:
```python
# logger.py
class ModuleLogger:
    # ... implementation ...

# Create single instance at module level
logger = ModuleLogger("SingletonDemo")

# Usage in other files
from Source.utils.logger import logger
logger.info("Message")
```

**How It Works**:
1. Python caches imported modules
2. Module code runs once on first import
3. Subsequent imports get cached module
4. Instance created once at module level

**When to Use**: Simple utilities, most Pythonic approach

---

## Testing Singletons

### Reset Between Tests

```python
def test_singleton():
    # Reset before test
    MySingleton.reset_instance()

    # Test logic
    instance = MySingleton.get_instance()
    assert instance is not None

    # Clean up
    MySingleton.reset_instance()
```

### Thread-Safety Testing

```python
def test_thread_safety():
    import threading

    instances = []

    def worker():
        instance = MySingleton.get_instance()
        instances.append(id(instance))

    threads = [threading.Thread(target=worker) for _ in range(100)]
    [t.start() for t in threads]
    [t.join() for t in threads]

    # All should be same instance
    assert len(set(instances)) == 1
```

---

## For Complete Details

See the source files - they contain extensive comments explaining each line.

**Next**: Read [usage_guide.md](usage_guide.md) for practical guidelines.
