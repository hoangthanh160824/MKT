#!/usr/bin/env python3
"""
Basic Singleton Demonstration Runner

This script runs demonstrations of basic singleton behavior, including:
- Instance identity verification
- State sharing across references
- Comparison with thread-safe implementation

Run this script to see the singleton pattern in action!
"""

import sys
from pathlib import Path

# Add project root to path to enable imports
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from Source.demos.demo_basic import run_all_basic_demos


def main():
    """Main entry point for basic singleton demonstrations."""
    print("\n" + "=" * 70)
    print("  SINGLETON PATTERN DEMONSTRATION - Basic Behavior")
    print("=" * 70)
    print("\nThis demonstration will show you:")
    print("  • How singleton ensures only one instance exists")
    print("  • How state is shared across all references")
    print("  • The difference between basic and thread-safe singletons")
    print("\nWatch the output carefully to understand the pattern!\n")

    input("Press Enter to start the demonstrations...")

    try:
        run_all_basic_demos()

        print("\n" + "=" * 70)
        print("  KEY TAKEAWAYS")
        print("=" * 70)
        print("\n1. Singleton Pattern Purpose:")
        print("   → Ensures only ONE instance of a class exists")
        print("   → Provides global access to that instance\n")

        print("2. Instance Identity:")
        print("   → All variables referencing the singleton point to same object")
        print("   → id(instance1) == id(instance2) == id(instance3)\n")

        print("3. State Sharing:")
        print("   → Changes to singleton state are visible everywhere")
        print("   → No need to pass instance around as parameter\n")

        print("4. Thread Safety:")
        print("   → BasicSingleton: Simple but NOT thread-safe")
        print("   → ThreadSafeSingleton: More complex but production-ready\n")

        print("=" * 70)
        print("\nNext Steps:")
        print("  • Run 'python Executable/run_threading_demo.py' for thread-safety demo")
        print("  • Read 'Doc/singleton_pattern.md' for detailed explanation")
        print("  • Study source code in 'Source/singletons/' directory")
        print("\n")

    except Exception as e:
        print(f"\n✗ Error running demonstrations: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
