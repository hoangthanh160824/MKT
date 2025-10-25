# Singleton Pattern - Theory and Concepts

## Table of Contents

1. [What is the Singleton Pattern?](#what-is-the-singleton-pattern)
2. [When to Use Singleton](#when-to-use-singleton)
3. [Benefits and Drawbacks](#benefits-and-drawbacks)
4. [Common Use Cases](#common-use-cases)
5. [Anti-Patterns and Pitfalls](#anti-patterns-and-pitfalls)
6. [Alternatives to Singleton](#alternatives-to-singleton)

---

## What is the Singleton Pattern?

### Definition

The **Singleton pattern** is a creational design pattern that ensures a class has only one instance and provides a global point of access to that instance.

### Core Principles

1. **Single Instance**: Only one object of the class exists throughout the application lifecycle
2. **Global Access**: The instance is accessible from anywhere in the code
3. **Lazy Initialization**: Instance is created only when first needed (typically)
4. **Self-Instantiation**: The class controls its own instantiation

### Simple Analogy

Think of a singleton like a country's president:
- There's only one president at a time (single instance)
- Everyone knows who the president is (global access)
- The president is elected when needed (lazy initialization)
- The electoral system controls who becomes president (self-instantiation)

### Visual Representation

```
Regular Class:
MyClass() → Instance A
MyClass() → Instance B  (different instances)
MyClass() → Instance C

Singleton Class:
MySingleton() → Instance X
MySingleton() → Instance X  (same instance)
MySingleton() → Instance X  (same instance)
```

### Code Example

```python
# Regular class - creates multiple instances
class RegularClass:
    pass

obj1 = RegularClass()
obj2 = RegularClass()
print(id(obj1) == id(obj2))  # False - different instances

# Singleton - always returns same instance
class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

singleton1 = Singleton()
singleton2 = Singleton()
print(id(singleton1) == id(singleton2))  # True - same instance!
```

---

## When to Use Singleton

### Appropriate Use Cases ✅

Use Singleton when:

1. **Exactly one instance is required**
   - Example: Database connection pool manager
   - Reason: Multiple pools would waste resources

2. **Global access point needed**
   - Example: Application configuration
   - Reason: Every component needs access to config

3. **Resource is expensive to create**
   - Example: Logger instance
   - Reason: Save memory and initialization time

4. **Coordination required**
   - Example: Job scheduler
   - Reason: Multiple schedulers would conflict

5. **Centralized control needed**
   - Example: Cache manager
   - Reason: Single cache ensures consistency

### When NOT to Use Singleton ❌

Avoid Singleton when:

1. **Multiple instances might be needed later**
   - Future requirements may change
   - Hard to refactor from singleton to multiple instances

2. **Testing is important**
   - Singletons make unit testing difficult
   - Global state persists between tests

3. **Parallel processing is needed**
   - Single instance can become a bottleneck
   - May need multiple instances for different threads

4. **Simple module-level variable would suffice**
   - Python modules are naturally singletons
   - No need for complex pattern implementation

5. **You're just avoiding parameter passing**
   - Dependency injection is often better
   - Explicit dependencies are clearer

---

## Benefits and Drawbacks

### Benefits ✅

1. **Controlled Access**
   - Single point of control for the instance
   - Can add access logging, validation, etc.

2. **Reduced Memory Footprint**
   - Only one instance exists
   - Shared resources instead of duplicates

3. **Lazy Initialization**
   - Instance created only when needed
   - Faster application startup

4. **Global Access**
   - Accessible from anywhere
   - No need to pass instance around

5. **State Consistency**
   - All code sees the same state
   - No synchronization issues between instances

### Drawbacks ❌

1. **Global State**
   - Makes code harder to understand
   - Hidden dependencies
   - "Spooky action at a distance"

2. **Testing Difficulties**
   - Hard to mock or stub
   - State persists between tests
   - Tests may affect each other

3. **Tight Coupling**
   - Code becomes coupled to singleton
   - Difficult to change or replace

4. **Violates Single Responsibility Principle**
   - Class manages both its functionality AND its instantiation
   - Two reasons to change

5. **Concurrency Issues**
   - Thread-safety requires careful implementation
   - Can become performance bottleneck

6. **Hidden Dependencies**
   - Dependencies not visible in function signatures
   - Harder to understand and maintain

---

## Common Use Cases

### 1. Configuration Management

```python
class Config(metaclass=MetaclassSingleton):
    def __init__(self):
        self.settings = {}

    def load(self, file_path):
        # Load configuration once
        pass

    def get(self, key, default=None):
        return self.settings.get(key, default)

# Used throughout application
config = Config()
max_connections = config.get('max_connections', 100)
```

**Why Singleton?** Configuration loaded once, shared everywhere.

### 2. Database Connection Pool

```python
class DatabaseManager(metaclass=MetaclassSingleton):
    def __init__(self):
        self.connection_pool = create_pool()

    def execute_query(self, query):
        connection = self.connection_pool.get_connection()
        return connection.execute(query)

# Single pool for entire application
db = DatabaseManager()
```

**Why Singleton?** Expensive to create, should be shared.

### 3. Logging

```python
class Logger(metaclass=MetaclassSingleton):
    def __init__(self):
        self.file = open('app.log', 'a')

    def log(self, message):
        self.file.write(f"{datetime.now()}: {message}\n")

# Single log file for all components
logger = Logger()
logger.log("Application started")
```

**Why Singleton?** Centralized logging, single file handle.

### 4. Caching

```python
class Cache(metaclass=MetaclassSingleton):
    def __init__(self):
        self._cache = {}

    def get(self, key):
        return self._cache.get(key)

    def set(self, key, value):
        self._cache[key] = value

# Shared cache across application
cache = Cache()
```

**Why Singleton?** Shared cache ensures consistency.

---

## Anti-Patterns and Pitfalls

### 1. Using Singleton to Avoid Parameter Passing

**❌ Anti-Pattern:**
```python
class DataProcessor:
    def process(self):
        config = Config.get_instance()  # Hidden dependency
        return config.get('processing_mode')
```

**✅ Better:**
```python
class DataProcessor:
    def __init__(self, config):  # Explicit dependency
        self.config = config

    def process(self):
        return self.config.get('processing_mode')
```

### 2. Singleton with Mutable State

**❌ Problematic:**
```python
class Counter(metaclass=MetaclassSingleton):
    def __init__(self):
        self.count = 0  # Mutable state!

    def increment(self):
        self.count += 1
```

**Issue:** Global mutable state leads to unpredictable behavior, especially in concurrent scenarios.

### 3. Not Thread-Safe

**❌ Dangerous:**
```python
class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:  # Race condition!
            cls._instance = super().__new__(cls)
        return cls._instance
```

**Issue:** Multiple threads can create multiple instances.

### 4. Singleton Inheritance

**❌ Complicated:**
```python
class Base(metaclass=MetaclassSingleton):
    pass

class Derived(Base):
    pass
```

**Issue:** Inheritance and singleton don't mix well. Which is the singleton?

---

## Alternatives to Singleton

### 1. Dependency Injection

**Instead of:**
```python
class Service:
    def process(self):
        db = DatabaseManager.get_instance()
```

**Use:**
```python
class Service:
    def __init__(self, db):
        self.db = db

    def process(self):
        # Use self.db
```

**Benefits:** Testable, flexible, explicit dependencies.

### 2. Module-Level Variables (Python)

**Instead of:**
```python
class Config(metaclass=MetaclassSingleton):
    pass

config = Config.get_instance()
```

**Use:**
```python
# config.py
SETTINGS = {
    'key': 'value'
}

# other.py
from config import SETTINGS
```

**Benefits:** Simpler, more Pythonic, naturally singleton.

### 3. Monostate Pattern

**Instead of:** Singleton (one instance)

**Use:** Monostate (shared state, multiple instances)

```python
class Monostate:
    _shared_state = {}

    def __init__(self):
        self.__dict__ = self._shared_state
```

**Benefits:** Looks like regular class, shares state.

### 4. Factory Pattern

**Instead of:** Singleton controlling its own creation

**Use:** Factory that returns cached instance

```python
class Factory:
    _cache = {}

    def get_instance(self, key):
        if key not in self._cache:
            self._cache[key] = create_object(key)
        return self._cache[key]
```

**Benefits:** More flexible, easier to test.

---

## Summary

### Key Takeaways

1. **Singleton ensures only one instance exists**
2. **Use for expensive resources that should be shared**
3. **Be aware of testing difficulties**
4. **Consider alternatives like dependency injection**
5. **In Python, modules are natural singletons**

### Decision Checklist

Before implementing Singleton, ask:

- [ ] Do I truly need only ONE instance?
- [ ] Is global access really necessary?
- [ ] Will this make testing harder?
- [ ] Could I use dependency injection instead?
- [ ] Is a module-level variable sufficient?
- [ ] Am I just avoiding parameter passing?

If you answered "yes" to any of the last three, **reconsider using Singleton**.

---

**Next Steps:**
- Read [implementation_guide.md](implementation_guide.md) to see how to implement singletons
- Read [usage_guide.md](usage_guide.md) for practical guidelines
- Run demonstrations in `Executable/` to see singletons in action
