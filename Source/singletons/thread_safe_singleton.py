"""
Implementation Singleton Thread-Safe

Module này demo về Singleton pattern sẵn sàng cho production với đảm bảo
thread-safety. Nó sử dụng lock và double-checked locking pattern để đảm bảo chỉ
một instance được tạo ngay cả khi được truy cập bởi nhiều thread đồng thời.

Dùng implementation này cho:
- Ứng dụng production
- Môi trường multi-threaded
- Bất kỳ tình huống nào cần thread-safety

Pattern: Double-Checked Locking
1. Kiểm tra xem instance tồn tại (kiểm tra lần 1 - không cần lock)
2. Nếu chưa, acquire lock
3. Kiểm tra lại xem instance tồn tại (kiểm tra lần 2 - ngăn race condition)
4. Nếu vẫn chưa tồn tại, tạo instance
5. Release lock
"""

import threading
from datetime import datetime
from typing import Optional, Tuple, List


class ThreadSafeSingleton:
    """
    Implementation Singleton thread-safe sử dụng double-checked locking.

    Implementation này đảm bảo chỉ có một instance tồn tại ngay cả khi
    nhiều thread cố gắng truy cập Singleton đồng thời. Nó sử dụng
    double-checked locking pattern để giảm thiểu lock overhead.

    Tại Sao Double-Checked Locking?
    - Kiểm tra lần 1: Tránh acquire lock nếu instance đã tồn tại (performance)
    - Lock: Đảm bảo chỉ một thread có thể tạo instance
    - Kiểm tra lần 2: Ngăn race condition khi nhiều thread đã qua kiểm tra lần 1

    Attributes:
        _instance: Class variable lưu trữ Singleton instance
        _lock: Threading lock cho synchronization
        created_at: Timestamp khi instance được tạo
        access_count: Tổng số lần truy cập
        thread_access_log: Log của các tuple (thread_id, timestamp)

    Thread Safety: ✅ THREAD-SAFE
        Nhiều thread có thể gọi get_instance() đồng thời một cách an toàn.
    """

    # Class variables
    _instance: Optional['ThreadSafeSingleton'] = None
    _lock: threading.Lock = threading.Lock()

    def __new__(cls):
        """
        Kiểm soát việc tạo instance với double-checked locking thread-safe.

        Implementation này đảm bảo thread-safety:
        1. Fast path: Nếu instance tồn tại, trả về ngay (không lock)
        2. Slow path: Acquire lock, kiểm tra lại, tạo nếu cần

        Returns:
            Singleton instance (thread-safe)
        """
        # Kiểm tra lần 1 (không lock - fast path khi instance đã tồn tại)
        if cls._instance is None:
            # Acquire lock để tạo instance thread-safe
            with cls._lock:
                # Kiểm tra lần 2 (với lock - ngăn race condition)
                # Điều này rất quan trọng! Giữa kiểm tra lần 1 và acquire lock,
                # thread khác có thể đã tạo instance.
                if cls._instance is None:
                    # Thực sự tạo instance
                    cls._instance = super().__new__(cls)
                    # Khởi tạo instance attributes
                    cls._instance.created_at = datetime.now()
                    cls._instance.access_count = 0
                    cls._instance.thread_access_log: List[Tuple[int, datetime]] = []
        return cls._instance

    @classmethod
    def get_instance(cls) -> 'ThreadSafeSingleton':
        """
        Lấy Singleton instance (thread-safe).

        Phương thức này thread-safe và có thể được gọi từ nhiều thread
        đồng thời mà không có nguy cơ tạo nhiều instance.

        Returns:
            Singleton instance

        Example:
            >>> import threading
            >>> def worker():
            ...     instance = ThreadSafeSingleton.get_instance()
            ...     print(f"Thread {threading.current_thread().ident}: {id(instance)}")
            >>> threads = [threading.Thread(target=worker) for _ in range(10)]
            >>> [t.start() for t in threads]
            # Tất cả thread sẽ in ra cùng một instance ID!
        """
        if cls._instance is None:
            cls._instance = cls()

        # Log truy cập với thông tin thread (thread-safe)
        with cls._lock:
            cls._instance.access_count += 1
            cls._instance.thread_access_log.append(
                (threading.current_thread().ident, datetime.now())
            )

        return cls._instance

    @classmethod
    def reset_instance(cls) -> None:
        """
        Reset Singleton instance (thread-safe, chỉ cho testing).

        CẢNH BÁO: Chỉ dùng trong test. Acquire lock để đảm bảo thread-safety.

        Post-condition:
            _instance là None
            Lần gọi get_instance() tiếp theo tạo instance mới
        """
        with cls._lock:
            cls._instance = None

    def get_instance_info(self) -> dict:
        """
        Lấy thông tin về Singleton instance này (thread-safe).

        Returns:
            Dictionary chứa metadata của instance

        Thread Safety:
            Acquire lock khi đọc access log để ngăn race condition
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
        Lấy thống kê truy cập chi tiết bao gồm thông tin thread.

        Returns:
            Dictionary với:
                - total_accesses: Tổng số lần truy cập
                - unique_threads: Số lượng thread khác nhau đã truy cập instance
                - first_access: Timestamp của lần truy cập đầu tiên
                - last_access: Timestamp của lần truy cập gần nhất
                - thread_breakdown: Dict ánh xạ thread ID đến số lần truy cập

        Thread Safety:
            Acquire lock để đảm bảo snapshot nhất quán của thống kê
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

            # Đếm số lần truy cập mỗi thread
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


# Hàm tiện ích ở cấp module
def get_thread_safe_singleton() -> ThreadSafeSingleton:
    """
    Hàm cấp module để lấy thread-safe Singleton instance.

    Returns:
        ThreadSafeSingleton instance
    """
    return ThreadSafeSingleton.get_instance()


if __name__ == "__main__":
    # Self-test nhanh
    import time

    print("ThreadSafeSingleton Self-Test")
    print("=" * 50)

    # Test 1: Chức năng cơ bản
    s1 = ThreadSafeSingleton.get_instance()
    s2 = ThreadSafeSingleton.get_instance()
    print(f"Instance 1 ID: {id(s1)}")
    print(f"Instance 2 ID: {id(s2)}")
    print(f"Cùng instance: {id(s1) == id(s2)}")

    # Test 2: Thread-safety
    print("\nTest Thread-Safety (khởi chạy 20 thread):")
    instances = []

    def worker(worker_id):
        time.sleep(0.001 * worker_id)  # Làm các thread lệch nhau một chút
        instance = ThreadSafeSingleton.get_instance()
        instances.append(id(instance))

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(20)]
    [t.start() for t in threads]
    [t.join() for t in threads]

    # Tất cả instance nên có cùng ID
    unique_ids = set(instances)
    print(f"Số instance ID duy nhất: {len(unique_ids)}")
    print(f"Tất cả thread đều nhận cùng instance: {len(unique_ids) == 1}")

    # Test 3: Thống kê
    stats = s1.get_access_statistics()
    print("\nThống Kê Truy Cập:")
    print(f"  Tổng số lần truy cập: {stats['total_accesses']}")
    print(f"  Số thread duy nhất: {stats['unique_threads']}")
    print(f"  Phân bổ thread: {stats['thread_breakdown']}")

    print("\n✓ ThreadSafeSingleton hoạt động đúng (multi-threaded)")
