"""
Metaclass-Based Singleton Implementation

This module demonstrates an advanced singleton pattern using Python metaclasses.
A metaclass controls how classes themselves are created, allowing us to implement
singleton behavior that is automatically applied to any class using this metaclass.

Use this implementation for:
- Advanced Python developers
- When you need multiple different singleton classes
- When you want reusable singleton behavior
- Educational purposes to understand metaclasses

Advantages:
- Reusable across multiple classes
- Clean syntax (just set metaclass)
- Thread-safe by default
- No need to override __new__ in each class

Metaclass Concept:
- Classes are created by metaclasses
- By default, classes use 'type' as their metaclass
- Custom metaclasses can control class creation behavior
- Singleton metaclass: controls instantiation to ensure single instance
"""

import threading
from typing import Dict, Any, Optional


class MetaclassSingleton(type):
    """
    Metaclass that makes any class using it a singleton.

    This metaclass overrides the __call__ method, which is invoked when
    you "call" a class (i.e., create an instance). By controlling __call__,
    we can ensure only one instance is ever created.

    How it works:
    1. When SomeClass(metaclass=MetaclassSingleton) is defined,
       SomeClass becomes controlled by this metaclass
    2. When you call SomeClass(), it actually calls MetaclassSingleton.__call__
    3. __call__ checks if instance exists; if not, creates it
    4. Returns the single instance

    Thread Safety: ✅ THREAD-SAFE
        Uses lock to prevent race conditions during instance creation

    Example:
        >>> class MyClass(metaclass=MetaclassSingleton):
        ...     pass
        >>> obj1 = MyClass()
        >>> obj2 = MyClass()
        >>> assert id(obj1) == id(obj2)  # Same instance!
    """

    # Dictionary to store instances: {class: instance}
    # This allows multiple different classes to each be singletons
    _instances: Dict[type, Any] = {}

    # Lock for thread-safe instance creation
    _lock: threading.Lock = threading.Lock()

    def __call__(cls, *args, **kwargs):
        """
        Override class instantiation to implement singleton pattern.

        This method is called when you try to create an instance of a class
        that uses MetaclassSingleton as its metaclass.

        Args:
            *args: Positional arguments for __init__
            **kwargs: Keyword arguments for __init__

        Returns:
            The singleton instance of cls

        Thread Safety:
            Uses double-checked locking for thread-safe instance creation
        """
        # First check (fast path - no lock)
        if cls not in cls._instances:
            # Acquire lock for thread-safe creation
            with cls._lock:
                # Second check (with lock - prevent race condition)
                if cls not in cls._instances:
                    # Create instance using parent metaclass (type)
                    # This calls the class's __new__ and __init__ methods
                    instance = super().__call__(*args, **kwargs)
                    cls._instances[cls] = instance

        return cls._instances[cls]

    @classmethod
    def reset_instance(mcs, cls: type) -> None:
        """
        Reset a specific class's singleton instance.

        WARNING: For testing purposes only!

        Args:
            cls: The class whose instance should be reset

        Post-condition:
            cls no longer has a cached instance
            Next instantiation creates new instance
        """
        with mcs._lock:
            if cls in mcs._instances:
                del mcs._instances[cls]

    @classmethod
    def reset_all_instances(mcs) -> None:
        """
        Reset all singleton instances managed by this metaclass.

        WARNING: For testing purposes only!

        Post-condition:
            All classes using this metaclass have their instances cleared
        """
        with mcs._lock:
            mcs._instances.clear()


# Example class demonstrating metaclass singleton usage
class ConfigSingleton(metaclass=MetaclassSingleton):
    """
    Example singleton class using MetaclassSingleton.

    This demonstrates how simple it is to make a class a singleton
    using the metaclass approach - just set metaclass=MetaclassSingleton.

    No need to override __new__ or implement get_instance() - the
    metaclass handles everything!
    """

    def __init__(self):
        """
        Initialize the config singleton.

        Note: This will only be called ONCE when the instance is created.
        Subsequent calls to ConfigSingleton() will return the existing
        instance WITHOUT calling __init__ again.
        """
        self.config_data: Dict[str, Any] = {}
        self.initialized = True

    def set(self, key: str, value: Any) -> None:
        """Set a configuration value."""
        self.config_data[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        """Get a configuration value."""
        return self.config_data.get(key, default)

    def __str__(self) -> str:
        """String representation."""
        return f"ConfigSingleton(id={id(self)}, keys={len(self.config_data)})"


class LoggerSingleton(metaclass=MetaclassSingleton):
    """
    Example logger singleton using MetaclassSingleton.

    This shows that multiple different classes can each be singletons
    using the same metaclass. ConfigSingleton and LoggerSingleton are
    each their own singleton - they don't interfere with each other.
    """

    def __init__(self):
        """Initialize the logger singleton."""
        self.logs: list = []
        self.initialized = True

    def log(self, message: str) -> None:
        """Add a log message."""
        from datetime import datetime
        self.logs.append({
            'timestamp': datetime.now(),
            'message': message
        })

    def get_logs(self) -> list:
        """Get all log messages."""
        return self.logs.copy()

    def __str__(self) -> str:
        """String representation."""
        return f"LoggerSingleton(id={id(self)}, logs={len(self.logs)})"


if __name__ == "__main__":
    # Self-test
    print("MetaclassSingleton Self-Test")
    print("=" * 50)

    # Test 1: Basic singleton behavior with ConfigSingleton
    print("\nTest 1: ConfigSingleton")
    config1 = ConfigSingleton()
    config2 = ConfigSingleton()
    print(f"Config 1 ID: {id(config1)}")
    print(f"Config 2 ID: {id(config2)}")
    print(f"Same instance: {id(config1) == id(config2)}")

    # Test 2: State sharing
    config1.set('app_name', 'Singleton Demo')
    config1.set('version', '1.0')
    print(f"\nConfig 2 sees config1's data: {config2.get('app_name')}")

    # Test 3: LoggerSingleton is separate from ConfigSingleton
    print("\nTest 3: LoggerSingleton (separate from ConfigSingleton)")
    logger1 = LoggerSingleton()
    logger2 = LoggerSingleton()
    print(f"Logger 1 ID: {id(logger1)}")
    print(f"Logger 2 ID: {id(logger2)}")
    print(f"Same instance: {id(logger1) == id(logger2)}")
    print(f"Different from Config: {id(logger1) != id(config1)}")

    # Test 4: State sharing in logger
    logger1.log("First message")
    logger1.log("Second message")
    print(f"\nLogger 2 sees logger1's logs: {len(logger2.get_logs())} messages")

    # Test 5: Thread safety
    import time

    print("\nTest 5: Thread-safety with 20 threads")
    config_instances = []
    logger_instances = []

    def worker(worker_id):
        time.sleep(0.001 * worker_id)
        c = ConfigSingleton()
        l = LoggerSingleton()
        config_instances.append(id(c))
        logger_instances.append(id(l))

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(20)]
    [t.start() for t in threads]
    [t.join() for t in threads]

    print(f"Unique Config IDs: {len(set(config_instances))}")
    print(f"Unique Logger IDs: {len(set(logger_instances))}")
    print(f"All threads got same instances: {len(set(config_instances)) == 1 and len(set(logger_instances)) == 1}")

    print("\n✓ MetaclassSingleton working correctly")
    print("\nKey Advantage: Just add 'metaclass=MetaclassSingleton' to any class!")
