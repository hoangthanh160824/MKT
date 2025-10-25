# Singleton Pattern - Usage Guide

## Running Demonstrations

### All Demonstrations
```bash
python Executable/run_all_demos.py
```

### Individual Demonstrations
```bash
python Executable/run_basic_demo.py
python Executable/run_threading_demo.py
python Executable/run_database_demo.py
```

## Choosing the Right Implementation

| Use Case | Implementation | Reason |
|----------|---------------|---------|
| Single-threaded app | BasicSingleton | Simplest, fastest |
| Multi-threaded app | ThreadSafeSingleton | Thread-safe |
| Multiple singleton classes | MetaclassSingleton | Reusable pattern |
| Simple utility | Module-level variable | Most Pythonic |

## Best Practices

### DO ✅

1. **Use for expensive resources**
   ```python
   class DatabasePool(metaclass=MetaclassSingleton):
       def __init__(self):
           self.pool = create_expensive_pool()
   ```

2. **Make thread-safe in production**
   ```python
   # Use ThreadSafeSingleton or MetaclassSingleton
   ```

3. **Provide reset for testing**
   ```python
   @classmethod
   def reset_instance(cls):
       cls._instance = None
   ```

### DON'T ❌

1. **Don't use just to avoid parameters**
   ```python
   # Bad
   def process():
       config = Config.get_instance()

   # Good
   def process(config):
       # Use config
   ```

2. **Don't forget thread-safety**
   ```python
   # Bad - race condition
   if cls._instance is None:
       cls._instance = create()

   # Good - thread-safe
   with cls._lock:
       if cls._instance is None:
           cls._instance = create()
   ```

## Common Pitfalls

### 1. Testing Difficulties

**Problem**: Singleton state persists between tests

**Solution**: Reset in setUp/tearDown
```python
def setUp(self):
    MySingleton.reset_instance()
```

### 2. Hidden Dependencies

**Problem**: Hard to see what a function depends on

**Solution**: Use dependency injection
```python
def process(config):  # Explicit dependency
    # ...
```

### 3. Thread-Safety

**Problem**: Multiple instances created in concurrent access

**Solution**: Use locks and double-checked locking

## Exercises

### Exercise 1: Implement a Cache Singleton

Create a thread-safe cache singleton that stores key-value pairs.

### Exercise 2: Test Thread-Safety

Write a test that spawns 100 threads and verifies only one instance exists.

### Exercise 3: Convert to Dependency Injection

Take a class using singleton and refactor to use dependency injection.

---

**For more details**: See source code comments and [implementation_guide.md](implementation_guide.md)
