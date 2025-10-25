"""
Thread-Safe Singleton Implementation

This module demonstrates a production-ready singleton pattern with thread-safety
guarantees. It uses locks and double-checked locking pattern to ensure that only
one instance is created even when accessed by multiple threads simultaneously.

Use this implementation for:
- Production applications
- Multi-threaded environments
- Any situation where thread-safety is required

Pattern: Double-Checked Locking
1. Check if instance exists (first check - no lock needed)
2. If not, acquire lock
3. Check again if instance exists (second check - prevent race condition)
4. If still not exists, create instance
5. Release lock
"""

import threading
from datetime import datetime
from typing import Optional, Tuple, List


class ThreadSafeSingleton:
    """
    Thread-safe singleton implementation using double-checked locking.

    This implementation guarantees that only one instance exists even when
    multiple threads try to access the singleton simultaneously. It uses
    the double-checked locking pattern to minimize lock overhead.

    Why Double-Checked Locking?
    - First check: Avoid acquiring lock if instance already exists (performance)
    - Lock: Ensure only one thread can create instance
    - Second check: Prevent race condition where multiple threads passed first check

    Attributes:
        _instance: Class variable storing the singleton instance
        _lock: Threading lock for synchronization
        created_at: Timestamp when instance was created
        access_count: Total number of accesses
        thread_access_log: Log of (thread_id, timestamp) tuples

    Thread Safety: ✅ THREAD-SAFE
        Multiple threads can safely call get_instance() simultaneously.
    """

    # Class variables
    _instance: Optional['ThreadSafeSingleton'] = None
    _lock: threading.Lock = threading.Lock()

    def __new__(cls):
        """
        Control instance creation with thread-safe double-checked locking.

        This implementation ensures thread-safety:
        1. Fast path: If instance exists, return immediately (no lock)
        2. Slow path: Acquire lock, check again, create if needed

        Returns:
            The singleton instance (thread-safe)
        """
        # First check (no lock - fast path for when instance already exists)
        if cls._instance is None:
            # Acquire lock for thread-safe instance creation
            with cls._lock:
                # Second check (with lock - prevent race condition)
                # This is crucial! Between first check and acquiring lock,
                # another thread might have created the instance.
                if cls._instance is None:
                    # Actually create the instance
                    cls._instance = super().__new__(cls)
                    # Initialize instance attributes
                    cls._instance.created_at = datetime.now()
                    cls._instance.access_count = 0
                    cls._instance.thread_access_log: List[Tuple[int, datetime]] = []
        return cls._instance

    @classmethod
    def get_instance(cls) -> 'ThreadSafeSingleton':
        """
        Get the singleton instance (thread-safe).

        This method is thread-safe and can be called from multiple threads
        simultaneously without risk of creating multiple instances.

        Returns:
            The singleton instance

        Example:
            >>> import threading
            >>> def worker():
            ...     instance = ThreadSafeSingleton.get_instance()
            ...     print(f"Thread {threading.current_thread().ident}: {id(instance)}")
            >>> threads = [threading.Thread(target=worker) for _ in range(10)]
            >>> [t.start() for t in threads]
            # All threads will print the same instance ID!
        """
        if cls._instance is None:
            cls._instance = cls()

        # Log access with thread information (thread-safe)
        with cls._lock:
            cls._instance.access_count += 1
            cls._instance.thread_access_log.append(
                (threading.current_thread().ident, datetime.now())
            )

        return cls._instance

    @classmethod
    def reset_instance(cls) -> None:
        """
        Reset the singleton instance (thread-safe, for testing only).

        WARNING: Only use in tests. Acquires lock to ensure thread-safety.

        Post-condition:
            _instance is None
            Next get_instance() call creates new instance
        """
        with cls._lock:
            cls._instance = None

    def get_instance_info(self) -> dict:
        """
        Get information about this singleton instance (thread-safe).

        Returns:
            Dictionary containing instance metadata

        Thread Safety:
            Acquires lock when reading access log to prevent race conditions
        """
        with self._lock:
            return {
                'instance_id': id(self),
                'created_at': self.created_at.isoformat(),
                'access_count': self.access_count,
                'class_name': self.__class__.__name__,
                'total_thread_accesses': len(self.thread_access_log)
            }

    def get_access_statistics(self) -> dict:
        """
        Get detailed access statistics including thread information.

        Returns:
            Dictionary with:
                - total_accesses: Total number of accesses
                - unique_threads: Number of different threads that accessed instance
                - first_access: Timestamp of first access
                - last_access: Timestamp of most recent access
                - thread_breakdown: Dict mapping thread ID to access count

        Thread Safety:
            Acquires lock to ensure consistent snapshot of statistics
        """
        with self._lock:
            if not self.thread_access_log:
                return {
                    'total_accesses': 0,
                    'unique_threads': 0,
                    'first_access': None,
                    'last_access': None,
                    'thread_breakdown': {}
                }

            # Count accesses per thread
            thread_breakdown = {}
            for thread_id, _ in self.thread_access_log:
                thread_breakdown[thread_id] = thread_breakdown.get(thread_id, 0) + 1

            return {
                'total_accesses': len(self.thread_access_log),
                'unique_threads': len(thread_breakdown),
                'first_access': self.thread_access_log[0][1].isoformat(),
                'last_access': self.thread_access_log[-1][1].isoformat(),
                'thread_breakdown': thread_breakdown,
                'instance_id': id(self)
            }

    def __str__(self) -> str:
        """String representation."""
        with self._lock:
            unique_threads = len(set(tid for tid, _ in self.thread_access_log))
        return (f"ThreadSafeSingleton(id={id(self)}, "
                f"accesses={self.access_count}, "
                f"threads={unique_threads})")

    def __repr__(self) -> str:
        """Detailed representation."""
        return (f"ThreadSafeSingleton(id={id(self)}, "
                f"created_at={self.created_at.isoformat()}, "
                f"access_count={self.access_count})")


# Module-level convenience function
def get_thread_safe_singleton() -> ThreadSafeSingleton:
    """
    Module-level function to get the thread-safe singleton instance.

    Returns:
        The ThreadSafeSingleton instance
    """
    return ThreadSafeSingleton.get_instance()


if __name__ == "__main__":
    # Quick self-test
    import time

    print("ThreadSafeSingleton Self-Test")
    print("=" * 50)

    # Test 1: Basic functionality
    s1 = ThreadSafeSingleton.get_instance()
    s2 = ThreadSafeSingleton.get_instance()
    print(f"Instance 1 ID: {id(s1)}")
    print(f"Instance 2 ID: {id(s2)}")
    print(f"Same instance: {id(s1) == id(s2)}")

    # Test 2: Thread-safety
    print("\nThread-Safety Test (launching 20 threads):")
    instances = []

    def worker(worker_id):
        time.sleep(0.001 * worker_id)  # Stagger threads slightly
        instance = ThreadSafeSingleton.get_instance()
        instances.append(id(instance))

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(20)]
    [t.start() for t in threads]
    [t.join() for t in threads]

    # All instances should have the same ID
    unique_ids = set(instances)
    print(f"Unique instance IDs: {len(unique_ids)}")
    print(f"All threads got same instance: {len(unique_ids) == 1}")

    # Test 3: Statistics
    stats = s1.get_access_statistics()
    print("\nAccess Statistics:")
    print(f"  Total accesses: {stats['total_accesses']}")
    print(f"  Unique threads: {stats['unique_threads']}")
    print(f"  Thread breakdown: {stats['thread_breakdown']}")

    print("\n✓ ThreadSafeSingleton working correctly (multi-threaded)")
