"""
Module Demo về Threading

Module này demo về thread-safety của các implementation Singleton
bằng cách spawn nhiều thread truy cập Singleton đồng thời.
"""

import threading
import time
from typing import List
from Source.singletons.thread_safe_singleton import ThreadSafeSingleton


def print_header(title: str) -> None:
    """In header được format cho các phần demo."""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60 + "\n")


def demonstrate_thread_safe_access():
    """
    Demo Singleton thread-safe với nhiều thread.

    Spawn 20 thread đều cố gắng truy cập Singleton đồng thời.
    Tất cả thread nên nhận được cùng một instance.
    """
    print_header("DEMO: Truy Cập Thread-Safe Singleton")

    # Reset để bắt đầu mới
    ThreadSafeSingleton.reset_instance()

    print("Demo này sẽ:")
    print("  1. Spawn 20 thread đồng thời")
    print("  2. Mỗi thread sẽ truy cập ThreadSafeSingleton")
    print("  3. Thu thập instance ID từ mỗi thread")
    print("  4. Xác minh tất cả thread đều nhận CÙNG instance\n")

    # Thu thập instance ID từ các thread
    instance_ids: List[int] = []
    lock = threading.Lock()  # Cho việc append list thread-safe

    def worker(thread_num: int):
        """Hàm worker chạy bởi mỗi thread."""
        # Thêm delay nhỏ để tăng khả năng đồng thời
        time.sleep(0.001 * thread_num)

        # Lấy Singleton instance
        instance = ThreadSafeSingleton.get_instance()
        instance_id = id(instance)

        # Append thread-safe
        with lock:
            instance_ids.append(instance_id)

        # In từ thread (output có thể xen kẽ)
        thread_id = threading.current_thread().ident
        print(f"  Thread {thread_num:2d} (ID: {thread_id}): Instance ID = {instance_id}")

    # Tạo và start thread
    print("Đang khởi động 20 thread...\n")
    threads = [threading.Thread(target=worker, args=(i,)) for i in range(20)]

    start_time = time.time()
    for thread in threads:
        thread.start()

    # Đợi tất cả thread hoàn thành
    for thread in threads:
        thread.join()

    elapsed_time = time.time() - start_time

    # Phân tích kết quả
    print(f"\nTất cả thread hoàn thành trong {elapsed_time:.4f} giây")
    print(f"\nKết quả:")
    print(f"  Tổng số thread: {len(instance_ids)}")
    print(f"  Số instance ID duy nhất: {len(set(instance_ids))}")
    print(f"  Tất cả đều là cùng instance: {len(set(instance_ids)) == 1}")

    if len(set(instance_ids)) == 1:
        print("\n✓ THÀNH CÔNG: Tất cả thread nhận được CÙNG instance!")
        print("  Singleton là thread-safe.\n")
    else:
        print("\n✗ THẤT BẠI: Các thread nhận được instance KHÁC NHAU!")
        print("  Điều này không nên xảy ra với ThreadSafeSingleton.\n")

    # Hiển thị thống kê
    instance = ThreadSafeSingleton.get_instance()
    stats = instance.get_access_statistics()
    print("Thống kê Singleton:")
    print(f"  Tổng số lần truy cập: {stats['total_accesses']}")
    print(f"  Số thread duy nhất: {stats['unique_threads']}")
    print(f"  Phân bổ thread: {len(stats['thread_breakdown'])} thread\n")


def demonstrate_concurrent_state_access():
    """
    Demo rằng state vẫn nhất quán qua việc truy cập đồng thời.

    Nhiều thread đọc và xác minh cùng một state Singleton.
    """
    print_header("DEMO: Truy Cập State Đồng Thời")

    # Reset và đặt state ban đầu
    ThreadSafeSingleton.reset_instance()
    singleton = ThreadSafeSingleton.get_instance()

    print("Đang test truy cập đọc đồng thời vào state Singleton...\n")

    results: List[bool] = []
    lock = threading.Lock()

    def verify_state(thread_num: int):
        """Mỗi thread xác minh nó thấy state đúng."""
        instance = ThreadSafeSingleton.get_instance()
        info = instance.get_instance_info()

        # Xác minh instance ID khớp
        expected_id = id(singleton)
        actual_id = info['instance_id']
        is_correct = (expected_id == actual_id)

        with lock:
            results.append(is_correct)

        print(f"  Thread {thread_num:2d}: Đã xác minh instance ID {'✓' if is_correct else '✗'}")

    # Tạo và chạy thread
    print("Đang khởi động 15 thread để xác minh state...\n")
    threads = [threading.Thread(target=verify_state, args=(i,)) for i in range(15)]

    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    # Kiểm tra kết quả
    print(f"\nKết quả:")
    print(f"  Tổng số lần xác minh: {len(results)}")
    print(f"  Thành công: {sum(results)}")
    print(f"  Thất bại: {len(results) - sum(results)}")
    print(f"  Tất cả đều đúng: {all(results)}")

    if all(results):
        print("\n✓ THÀNH CÔNG: Tất cả thread thấy state nhất quán!\n")
    else:
        print("\n✗ THẤT BẠI: Một số thread thấy state không nhất quán.\n")


def demonstrate_performance_impact():
    """
    Demo về tác động performance của thread-safe locking.

    So sánh thời gian truy cập cho Singleton instance.
    """
    print_header("DEMO: Cân Nhắc về Performance")

    ThreadSafeSingleton.reset_instance()

    print("Đang đo thời gian truy cập cho ThreadSafeSingleton...\n")

    # Khởi động
    ThreadSafeSingleton.get_instance()

    # Đo truy cập tuần tự
    iterations = 10000
    start = time.time()
    for _ in range(iterations):
        ThreadSafeSingleton.get_instance()
    elapsed = time.time() - start

    print(f"Truy cập tuần tự ({iterations} lần lặp):")
    print(f"  Tổng thời gian: {elapsed:.4f} giây")
    print(f"  Thời gian mỗi lần truy cập: {(elapsed / iterations) * 1000000:.2f} microseconds")
    print(f"  Số lần truy cập mỗi giây: {iterations / elapsed:.0f}\n")

    print("Lưu ý: Sau lần tạo đầu tiên, truy cập rất nhanh!")
    print("  Double-checked locking pattern giảm thiểu overhead.")
    print("  Kiểm tra lần 1 tránh acquire lock trong trường hợp thông thường.\n")


def run_all_threading_demos():
    """Chạy tất cả các demo về threading theo thứ tự."""
    print("\n")
    print("*" * 60)
    print("  DEMO VỀ THREADING")
    print("*" * 60)

    demonstrate_thread_safe_access()
    demonstrate_concurrent_state_access()
    demonstrate_performance_impact()

    print("=" * 60)
    print("  Tất cả demo về threading đã hoàn thành thành công!")
    print("=" * 60)
    print()


if __name__ == "__main__":
    # Chạy demo khi module được thực thi trực tiếp
    run_all_threading_demos()
