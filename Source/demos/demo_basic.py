"""
Basic Singleton Demonstration Module

This module contains functions to demonstrate basic singleton behavior,
including instance identity and state sharing.
"""

from Source.singletons.basic_singleton import BasicSingleton
from Source.singletons.thread_safe_singleton import ThreadSafeSingleton


def print_header(title: str) -> None:
    """Print a formatted header for demonstration sections."""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60 + "\n")


def demonstrate_instance_identity():
    """
    Demonstrate that multiple calls return the same instance.

    This shows the core singleton behavior: only one instance exists.
    """
    print_header("DEMONSTRATION 1: Instance Identity")

    print("Creating first instance using BasicSingleton.get_instance()...")
    instance1 = BasicSingleton.get_instance()
    print(f"Instance 1 ID: {id(instance1)}")
    print(f"Instance 1: {instance1}\n")

    print("Creating second instance using BasicSingleton.get_instance()...")
    instance2 = BasicSingleton.get_instance()
    print(f"Instance 2 ID: {id(instance2)}")
    print(f"Instance 2: {instance2}\n")

    print("Creating third instance using BasicSingleton() directly...")
    instance3 = BasicSingleton()
    print(f"Instance 3 ID: {id(instance3)}")
    print(f"Instance 3: {instance3}\n")

    # Verify they're all the same
    print("Verification:")
    print(f"  instance1 is instance2: {instance1 is instance2}")
    print(f"  instance2 is instance3: {instance2 is instance3}")
    print(f"  instance1 is instance3: {instance1 is instance3}")
    print(f"  All same instance: {instance1 is instance2 is instance3}")

    print("\n✓ Result: All three variables reference the SAME instance!")
    print("  This proves the singleton pattern is working.\n")


def demonstrate_state_sharing():
    """
    Demonstrate that state changes are visible across all references.

    Since there's only one instance, all references see the same state.
    """
    print_header("DEMONSTRATION 2: State Sharing")

    # Reset to start fresh
    BasicSingleton.reset_instance()

    print("Getting first reference to singleton...")
    ref1 = BasicSingleton.get_instance()
    info1 = ref1.get_instance_info()
    print(f"Initial access count: {info1['access_count']}\n")

    print("Getting second reference to singleton...")
    ref2 = BasicSingleton.get_instance()
    info2 = ref2.get_instance_info()
    print(f"Access count via ref2: {info2['access_count']}")
    print("  (Notice it increased because we called get_instance again)\n")

    print("Getting third reference...")
    ref3 = BasicSingleton.get_instance()
    info3 = ref3.get_instance_info()
    print(f"Access count via ref3: {info3['access_count']}\n")

    print("Verification:")
    print(f"  ref1 access_count: {ref1.get_instance_info()['access_count']}")
    print(f"  ref2 access_count: {ref2.get_instance_info()['access_count']}")
    print(f"  ref3 access_count: {ref3.get_instance_info()['access_count']}")
    print(f"  All show same value: {ref1.access_count == ref2.access_count == ref3.access_count}")

    print("\n✓ Result: All references see the SAME state!")
    print("  Changes to state through one reference are visible through all others.\n")


def demonstrate_thread_safe_comparison():
    """
    Compare BasicSingleton and ThreadSafeSingleton side by side.

    Shows the difference in implementation complexity and features.
    """
    print_header("DEMONSTRATION 3: Basic vs Thread-Safe Comparison")

    # Reset both
    BasicSingleton.reset_instance()
    ThreadSafeSingleton.reset_instance()

    print("Creating BasicSingleton instance:")
    basic = BasicSingleton.get_instance()
    basic_info = basic.get_instance_info()
    print(f"  Type: {basic_info['class_name']}")
    print(f"  ID: {basic_info['instance_id']}")
    print(f"  Thread-safe: NO (not recommended for production)\n")

    print("Creating ThreadSafeSingleton instance:")
    thread_safe = ThreadSafeSingleton.get_instance()
    ts_info = thread_safe.get_instance_info()
    print(f"  Type: {ts_info['class_name']}")
    print(f"  ID: {ts_info['instance_id']}")
    print(f"  Thread-safe: YES (recommended for production)")
    print(f"  Additional features: Access logging, statistics\n")

    print("ThreadSafeSingleton statistics:")
    stats = thread_safe.get_access_statistics()
    print(f"  Total accesses: {stats['total_accesses']}")
    print(f"  Unique threads: {stats['unique_threads']}")

    print("\n✓ Key Difference:")
    print("  BasicSingleton: Simple, fast, but NOT thread-safe")
    print("  ThreadSafeSingleton: More complex, thread-safe, production-ready\n")


def run_all_basic_demos():
    """Run all basic demonstrations in sequence."""
    print("\n")
    print("*" * 60)
    print("  BASIC SINGLETON DEMONSTRATIONS")
    print("*" * 60)

    demonstrate_instance_identity()
    demonstrate_state_sharing()
    demonstrate_thread_safe_comparison()

    print("=" * 60)
    print("  All basic demonstrations completed successfully!")
    print("=" * 60)
    print()


if __name__ == "__main__":
    # Run demonstrations when module is executed directly
    run_all_basic_demos()
