"""
Module Demo Database với Singleton

Module này demo về ứng dụng thực tế của Singleton pattern:
quản lý database connection trong môi trường multi-threaded.
"""

import sys
from pathlib import Path

# Thêm project root vào path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

import threading
import time
from typing import List
from Source.singletons.database_manager import DatabaseManager


def print_header(title: str) -> None:
    """In header được format cho các phần demo."""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60 + "\n")


def demonstrate_singleton_connection():
    """
    Demo rằng chỉ có MỘT database connection tồn tại.

    Điều này quan trọng vì:
    - Tiết kiệm tài nguyên hệ thống
    - Tránh conflict khi ghi database
    - Dễ dàng quản lý transaction
    """
    print_header("DEMO 1: Singleton Database Connection")

    print("Tạo nhiều database manager instances...")

    # Tạo 3 "instances"
    db1 = DatabaseManager.get_instance()
    db2 = DatabaseManager.get_instance()
    db3 = DatabaseManager()

    print(f"Instance 1 ID: {id(db1)}")
    print(f"Instance 2 ID: {id(db2)}")
    print(f"Instance 3 ID: {id(db3)}")

    print(f"\nKiểm tra:")
    print(f"  db1 is db2: {db1 is db2}")
    print(f"  db2 is db3: {db2 is db3}")
    print(f"  Tất cả đều là cùng instance: {db1 is db2 is db3}")

    print("\n✓ Kết quả: Tất cả đều chia sẻ CÙNG MỘT database connection!")
    print("  Điều này đảm bảo không có conflict khi truy cập database.\n")


def demonstrate_database_operations():
    """
    Demo các thao tác database cơ bản với Singleton.
    """
    print_header("DEMO 2: Thao Tác Database Cơ Bản")

    db = DatabaseManager.get_instance()

    # Query: Lấy tất cả users
    print("1. SELECT: Lấy danh sách users")
    users = db.execute_query("SELECT username, email FROM users LIMIT 5")

    for user in users:
        print(f"   - {user['username']}: {user['email']}")

    # Insert: Thêm user mới
    print("\n2. INSERT: Thêm user mới")
    try:
        timestamp = int(time.time())
        affected = db.execute_update(
            "INSERT INTO users (username, email) VALUES (?, ?)",
            (f"demo_user_{timestamp}", f"demo{timestamp}@example.com")
        )
        print(f"   ✓ Đã thêm {affected} user")
    except Exception as e:
        print(f"   ⚠ Lưu ý: {e}")

    # Query: Đếm số users
    print("\n3. COUNT: Đếm tổng số users")
    result = db.execute_query("SELECT COUNT(*) as total FROM users")
    print(f"   Tổng số users: {result[0]['total']}")

    # Query: Lấy config
    print("\n4. SELECT: Lấy cấu hình hệ thống")
    configs = db.execute_query("SELECT key, value FROM config LIMIT 3")

    for config in configs:
        print(f"   {config['key']}: {config['value']}")

    print("\n✓ Tất cả thao tác database thành công!")


def demonstrate_thread_safety():
    """
    Demo thread-safety của DatabaseManager Singleton.

    Nhiều thread có thể truy cập database đồng thời một cách an toàn.
    """
    print_header("DEMO 3: Thread-Safe Database Access")

    print("Demo này sẽ:")
    print("  1. Tạo 10 thread đồng thời")
    print("  2. Mỗi thread thực hiện query database")
    print("  3. Thu thập instance ID từ mỗi thread")
    print("  4. Xác minh tất cả thread dùng CÙNG instance\n")

    instance_ids: List[int] = []
    lock = threading.Lock()

    def worker(thread_num: int):
        """Worker function chạy bởi mỗi thread."""
        # Delay nhỏ để tăng concurrency
        time.sleep(0.001 * thread_num)

        # Lấy DatabaseManager và thực hiện query
        db = DatabaseManager.get_instance()
        instance_id = id(db)

        # Query database
        users = db.execute_query("SELECT COUNT(*) as count FROM users")
        user_count = users[0]['count']

        # Thread-safe append
        with lock:
            instance_ids.append(instance_id)

        print(f"  Thread {thread_num:2d}: Instance ID = {instance_id}, Users = {user_count}")

    # Tạo và chạy threads
    print("Đang khởi động 10 threads...\n")
    threads = [threading.Thread(target=worker, args=(i,)) for i in range(10)]

    start_time = time.time()
    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()

    elapsed = time.time() - start_time

    # Phân tích kết quả
    print(f"\nTất cả threads hoàn thành trong {elapsed:.4f} giây")
    print(f"\nKết quả:")
    print(f"  Tổng số threads: {len(instance_ids)}")
    print(f"  Số instance ID duy nhất: {len(set(instance_ids))}")
    print(f"  Tất cả đều dùng cùng instance: {len(set(instance_ids)) == 1}")

    if len(set(instance_ids)) == 1:
        print("\n✓ THÀNH CÔNG: Tất cả threads chia sẻ CÙNG database connection!")
        print("  Điều này đảm bảo không có conflict và tiết kiệm tài nguyên.\n")
    else:
        print("\n✗ LỖI: Có nhiều database connection được tạo!")


def demonstrate_statistics():
    """
    Demo thống kê về database usage.
    """
    print_header("DEMO 4: Thống Kê Database Usage")

    db = DatabaseManager.get_instance()
    stats = db.get_statistics()

    print("Thống kê DatabaseManager:")
    for key, value in stats.items():
        print(f"  {key}: {value}")

    print("\n✓ Singleton pattern giúp dễ dàng theo dõi database usage!")


def run_all_database_demos():
    """Chạy tất cả các demo về database theo thứ tự."""
    print("\n")
    print("*" * 60)
    print("  DEMO VỀ DATABASE VỚI SINGLETON PATTERN")
    print("*" * 60)
    print("\nSingleton pattern là lý tưởng cho Database Manager vì:")
    print("  • Đảm bảo chỉ có MỘT database connection")
    print("  • Tránh lãng phí tài nguyên hệ thống")
    print("  • Quản lý transaction tập trung")
    print("  • Thread-safe cho môi trường concurrent")

    demonstrate_singleton_connection()
    demonstrate_database_operations()
    demonstrate_thread_safety()
    demonstrate_statistics()

    print("=" * 60)
    print("  Tất cả demo về database đã hoàn thành thành công!")
    print("=" * 60)
    print()


if __name__ == "__main__":
    # Chạy demo khi module được thực thi trực tiếp
    run_all_database_demos()
