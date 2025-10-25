#!/usr/bin/env python3
"""
Threading Demonstration Runner

This script demonstrates thread-safety of singleton implementations
by creating multiple concurrent threads that access singletons.

Run this to see how ThreadSafeSingleton handles concurrent access!
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from Source.demos.demo_threading import run_all_threading_demos


def main():
    """Main entry point for threading demonstrations."""
    print("\n" + "=" * 70)
    print("  SINGLETON PATTERN DEMONSTRATION - Thread Safety")
    print("=" * 70)
    print("\nThis demonstration will show you:")
    print("  • How multiple threads can safely access the same singleton")
    print("  • The importance of thread-safe implementation")
    print("  • Performance characteristics of thread-safe singletons")
    print("\nYou'll see output from multiple threads running concurrently!\n")

    input("Press Enter to start the threading demonstrations...")

    try:
        run_all_threading_demos()

        print("\n" + "=" * 70)
        print("  KEY TAKEAWAYS")
        print("=" * 70)
        print("\n1. Thread Safety is Critical:")
        print("   → Without proper locking, multiple instances can be created")
        print("   → Race conditions occur when threads access simultaneously\n")

        print("2. Double-Checked Locking:")
        print("   → First check: Fast path when instance exists (no lock)")
        print("   → Acquire lock: Only when instance doesn't exist")
        print("   → Second check: Prevent race condition between threads\n")

        print("3. Performance:")
        print("   → After first creation, access is extremely fast")
        print("   → Lock overhead only on first creation")
        print("   → Suitable for production use\n")

        print("4. When to Use:")
        print("   → Always use ThreadSafeSingleton in production")
        print("   → BasicSingleton only for single-threaded apps or learning\n")

        print("=" * 70)
        print("\nNext Steps:")
        print("  • Study 'Source/singletons/thread_safe_singleton.py'")
        print("  • Read about double-checked locking in Doc/implementation_guide.md")
        print("  • Try running with different thread counts\n")

    except Exception as e:
        print(f"\n✗ Error running demonstrations: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
