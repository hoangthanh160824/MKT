"""
Basic Singleton Implementation

This module demonstrates the classic singleton pattern using Python's __new__ method.
This is the simplest approach to implementing singleton, but it is NOT thread-safe.

Use this implementation for:
- Educational purposes to understand the core concept
- Single-threaded applications
- Situations where thread-safety is guaranteed by external means

Do NOT use this for:
- Multi-threaded applications
- Production code without thread-safety analysis
"""

from datetime import datetime
from typing import Optional


class BasicSingleton:
    """
    Classic singleton implementation using __new__ method.

    This implementation ensures only one instance exists by controlling
    object creation at the __new__ level. The __new__ method is called
    before __init__ and is responsible for creating the actual instance.

    Pattern:
    1. Store the single instance as a class variable (_instance)
    2. Override __new__ to check if instance already exists
    3. If instance exists, return it; otherwise create new one
    4. Provide class method get_instance() for explicit access

    Attributes:
        _instance: Class variable storing the singleton instance
        created_at: Timestamp when the instance was created
        access_count: Counter tracking how many times instance was accessed

    Thread Safety: ❌ NOT thread-safe
        Multiple threads calling get_instance() simultaneously may create
        multiple instances before any thread stores it in _instance.
    """

    # Class variable to store the single instance
    _instance: Optional['BasicSingleton'] = None

    def __new__(cls):
        """
        Control instance creation.

        This method is called BEFORE __init__ and is responsible for
        actually creating the instance object. By overriding it, we can
        prevent multiple instances from being created.

        Returns:
            The singleton instance (existing or newly created)

        How it works:
        1. Check if _instance already exists
        2. If yes, return existing instance
        3. If no, call parent __new__ to create instance and store it
        """
        if cls._instance is None:
            # Create new instance using parent class __new__
            cls._instance = super().__new__(cls)
            # Initialize instance attributes
            cls._instance.created_at = datetime.now()
            cls._instance.access_count = 0
        return cls._instance

    @classmethod
    def get_instance(cls) -> 'BasicSingleton':
        """
        Get the singleton instance (preferred access method).

        This is the recommended way to access the singleton instance.
        Using a class method makes the singleton pattern explicit and
        provides a clear API.

        Returns:
            The singleton instance

        Example:
            >>> singleton1 = BasicSingleton.get_instance()
            >>> singleton2 = BasicSingleton.get_instance()
            >>> assert id(singleton1) == id(singleton2)  # Same instance!
        """
        if cls._instance is None:
            cls._instance = cls()
        cls._instance.access_count += 1
        return cls._instance

    @classmethod
    def reset_instance(cls) -> None:
        """
        Reset the singleton instance (for testing purposes only).

        WARNING: This method should ONLY be used in tests to reset state
        between test cases. Never use this in production code.

        Post-condition:
            _instance is set to None
            Next get_instance() call will create a new instance
        """
        cls._instance = None

    def get_instance_info(self) -> dict:
        """
        Get information about this singleton instance.

        Returns:
            Dictionary containing:
                - instance_id: Unique ID of this instance (via id())
                - created_at: When the instance was created
                - access_count: How many times get_instance() was called
                - class_name: Name of the singleton class

        Example:
            >>> singleton = BasicSingleton.get_instance()
            >>> info = singleton.get_instance_info()
            >>> print(f"Instance ID: {info['instance_id']}")
        """
        return {
            'instance_id': id(self),
            'created_at': self.created_at.isoformat(),
            'access_count': self.access_count,
            'class_name': self.__class__.__name__
        }

    def __str__(self) -> str:
        """String representation of the singleton."""
        return f"BasicSingleton(id={id(self)}, access_count={self.access_count})"

    def __repr__(self) -> str:
        """Detailed representation of the singleton."""
        return (f"BasicSingleton(id={id(self)}, "
                f"created_at={self.created_at.isoformat()}, "
                f"access_count={self.access_count})")


# Module-level convenience function
def get_basic_singleton() -> BasicSingleton:
    """
    Module-level function to get the singleton instance.

    This demonstrates that singletons can be accessed at module level,
    making them similar to module-level variables but with lazy initialization.

    Returns:
        The BasicSingleton instance
    """
    return BasicSingleton.get_instance()


if __name__ == "__main__":
    # Quick self-test
    print("BasicSingleton Self-Test")
    print("=" * 50)

    # Test 1: Multiple calls return same instance
    s1 = BasicSingleton.get_instance()
    s2 = BasicSingleton.get_instance()
    s3 = BasicSingleton()

    print(f"Instance 1 ID: {id(s1)}")
    print(f"Instance 2 ID: {id(s2)}")
    print(f"Instance 3 ID: {id(s3)}")
    print(f"All same instance: {id(s1) == id(s2) == id(s3)}")

    # Test 2: Instance info
    print(f"\nInstance Info: {s1.get_instance_info()}")

    print("\n✓ BasicSingleton working correctly (single-threaded)")
