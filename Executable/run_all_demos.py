#!/usr/bin/env python3
"""
Master Demonstration Runner

This script runs ALL singleton pattern demonstrations in sequence:
1. Basic singleton behavior
2. Thread-safety demonstrations
3. Database integration (when available)

This is the recommended starting point for learning the singleton pattern!
"""

import sys
import time
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from Source.demos.demo_basic import run_all_basic_demos
from Source.demos.demo_threading import run_all_threading_demos


def print_section_separator(title: str):
    """Print a visual separator between demonstration sections."""
    print("\n\n")
    print("#" * 70)
    print(f"  {title}")
    print("#" * 70)
    print("\n")


def main():
    """Main entry point - runs all demonstrations."""
    print("\n" + "=" * 70)
    print("  SINGLETON PATTERN DEMONSTRATION PROJECT")
    print("  Complete Demonstration Suite")
    print("=" * 70)
    print("\nWelcome! This demonstration will teach you about the Singleton")
    print("design pattern through working examples and concurrent scenarios.")
    print("\nWhat you'll learn:")
    print("  ✓ What singleton pattern is and how it works")
    print("  ✓ How to implement singletons in Python")
    print("  ✓ Why thread-safety matters")
    print("  ✓ When to use (and NOT use) singletons")
    print("\nEstimated time: 3-5 minutes")
    print("\n" + "=" * 70 + "\n")

    input("Press Enter to begin the demonstrations...")

    start_time = time.time()

    try:
        # Part 1: Basic Demonstrations
        print_section_separator("PART 1: BASIC SINGLETON BEHAVIOR")
        run_all_basic_demos()

        input("\nPress Enter to continue to thread-safety demonstrations...")

        # Part 2: Threading Demonstrations
        print_section_separator("PART 2: THREAD-SAFETY DEMONSTRATIONS")
        run_all_threading_demos()

        # Final Summary
        elapsed_time = time.time() - start_time

        print("\n\n")
        print("=" * 70)
        print("  DEMONSTRATION COMPLETE!")
        print("=" * 70)
        print(f"\nTotal time: {elapsed_time:.2f} seconds")
        print("\nWhat you've learned:")
        print("  ✓ Singleton ensures only one instance exists")
        print("  ✓ All references point to the same object")
        print("  ✓ State is shared across the application")
        print("  ✓ Thread-safe implementation prevents race conditions")
        print("  ✓ Double-checked locking minimizes performance overhead")

        print("\n" + "=" * 70)
        print("  WHAT'S NEXT?")
        print("=" * 70)
        print("\n1. Read the Documentation:")
        print("   Start with: Doc/README.md")
        print("   Then read: Doc/singleton_pattern.md")

        print("\n2. Study the Source Code:")
        print("   Basic: Source/singletons/basic_singleton.py")
        print("   Thread-safe: Source/singletons/thread_safe_singleton.py")
        print("   Metaclass: Source/singletons/metaclass_singleton.py")

        print("\n3. Try the Exercises:")
        print("   See: Doc/usage_guide.md")

        print("\n4. Experiment:")
        print("   • Modify the code and see what happens")
        print("   • Implement your own singleton class")
        print("   • Try breaking thread-safety (remove locks)")

        print("\n" + "=" * 70)
        print("\nThank you for completing the Singleton Pattern demonstrations!")
        print("Happy coding! 🚀\n")

    except KeyboardInterrupt:
        print("\n\nDemonstration interrupted by user.")
        return 130

    except Exception as e:
        print(f"\n✗ Error running demonstrations: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
