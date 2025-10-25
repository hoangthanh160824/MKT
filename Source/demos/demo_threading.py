"""
Threading Demonstration Module

This module demonstrates thread-safety of singleton implementations
by spawning multiple threads that access singletons simultaneously.
"""

import threading
import time
from typing import List
from Source.singletons.thread_safe_singleton import ThreadSafeSingleton


def print_header(title: str) -> None:
    """Print a formatted header for demonstration sections."""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60 + "\n")


def demonstrate_thread_safe_access():
    """
    Demonstrate thread-safe singleton with multiple threads.

    Spawns 20 threads that all try to access the singleton simultaneously.
    All threads should receive the same instance.
    """
    print_header("DEMONSTRATION: Thread-Safe Singleton Access")

    # Reset to start fresh
    ThreadSafeSingleton.reset_instance()

    print("This demonstration will:")
    print("  1. Spawn 20 concurrent threads")
    print("  2. Each thread will access ThreadSafeSingleton")
    print("  3. Collect the instance ID from each thread")
    print("  4. Verify all threads got the SAME instance\n")

    # Collect instance IDs from threads
    instance_ids: List[int] = []
    lock = threading.Lock()  # For thread-safe list append

    def worker(thread_num: int):
        """Worker function run by each thread."""
        # Add small delay to increase chance of concurrency
        time.sleep(0.001 * thread_num)

        # Get singleton instance
        instance = ThreadSafeSingleton.get_instance()
        instance_id = id(instance)

        # Thread-safe append
        with lock:
            instance_ids.append(instance_id)

        # Print from thread (output may be interleaved)
        thread_id = threading.current_thread().ident
        print(f"  Thread {thread_num:2d} (ID: {thread_id}): Instance ID = {instance_id}")

    # Create and start threads
    print("Starting 20 threads...\n")
    threads = [threading.Thread(target=worker, args=(i,)) for i in range(20)]

    start_time = time.time()
    for thread in threads:
        thread.start()

    # Wait for all threads to complete
    for thread in threads:
        thread.join()

    elapsed_time = time.time() - start_time

    # Analyze results
    print(f"\nAll threads completed in {elapsed_time:.4f} seconds")
    print(f"\nResults:")
    print(f"  Total threads: {len(instance_ids)}")
    print(f"  Unique instance IDs: {len(set(instance_ids))}")
    print(f"  All same instance: {len(set(instance_ids)) == 1}")

    if len(set(instance_ids)) == 1:
        print("\n✓ SUCCESS: All threads received the SAME instance!")
        print("  The singleton is thread-safe.\n")
    else:
        print("\n✗ FAILURE: Threads received DIFFERENT instances!")
        print("  This should not happen with ThreadSafeSingleton.\n")

    # Show statistics
    instance = ThreadSafeSingleton.get_instance()
    stats = instance.get_access_statistics()
    print("Singleton statistics:")
    print(f"  Total accesses: {stats['total_accesses']}")
    print(f"  Unique threads: {stats['unique_threads']}")
    print(f"  Thread breakdown: {len(stats['thread_breakdown'])} threads\n")


def demonstrate_concurrent_state_access():
    """
    Demonstrate that state remains consistent across concurrent access.

    Multiple threads reading and verifying the same singleton state.
    """
    print_header("DEMONSTRATION: Concurrent State Access")

    # Reset and set initial state
    ThreadSafeSingleton.reset_instance()
    singleton = ThreadSafeSingleton.get_instance()

    print("Testing concurrent read access to singleton state...\n")

    results: List[bool] = []
    lock = threading.Lock()

    def verify_state(thread_num: int):
        """Each thread verifies it sees the correct state."""
        instance = ThreadSafeSingleton.get_instance()
        info = instance.get_instance_info()

        # Verify instance ID matches
        expected_id = id(singleton)
        actual_id = info['instance_id']
        is_correct = (expected_id == actual_id)

        with lock:
            results.append(is_correct)

        print(f"  Thread {thread_num:2d}: Verified instance ID {'✓' if is_correct else '✗'}")

    # Create and run threads
    print("Starting 15 threads to verify state...\n")
    threads = [threading.Thread(target=verify_state, args=(i,)) for i in range(15)]

    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    # Check results
    print(f"\nResults:")
    print(f"  Total verifications: {len(results)}")
    print(f"  Successful: {sum(results)}")
    print(f"  Failed: {len(results) - sum(results)}")
    print(f"  All correct: {all(results)}")

    if all(results):
        print("\n✓ SUCCESS: All threads saw consistent state!\n")
    else:
        print("\n✗ FAILURE: Some threads saw inconsistent state.\n")


def demonstrate_performance_impact():
    """
    Demonstrate the performance impact of thread-safe locking.

    Compares access time for singleton instance.
    """
    print_header("DEMONSTRATION: Performance Considerations")

    ThreadSafeSingleton.reset_instance()

    print("Measuring access time for ThreadSafeSingleton...\n")

    # Warm up
    ThreadSafeSingleton.get_instance()

    # Measure sequential access
    iterations = 10000
    start = time.time()
    for _ in range(iterations):
        ThreadSafeSingleton.get_instance()
    elapsed = time.time() - start

    print(f"Sequential access ({iterations} iterations):")
    print(f"  Total time: {elapsed:.4f} seconds")
    print(f"  Time per access: {(elapsed / iterations) * 1000000:.2f} microseconds")
    print(f"  Accesses per second: {iterations / elapsed:.0f}\n")

    print("Note: After first creation, access is very fast!")
    print("  The double-checked locking pattern minimizes overhead.")
    print("  First check avoids lock acquisition in the common case.\n")


def run_all_threading_demos():
    """Run all threading demonstrations in sequence."""
    print("\n")
    print("*" * 60)
    print("  THREADING DEMONSTRATIONS")
    print("*" * 60)

    demonstrate_thread_safe_access()
    demonstrate_concurrent_state_access()
    demonstrate_performance_impact()

    print("=" * 60)
    print("  All threading demonstrations completed successfully!")
    print("=" * 60)
    print()


if __name__ == "__main__":
    # Run demonstrations when module is executed directly
    run_all_threading_demos()
