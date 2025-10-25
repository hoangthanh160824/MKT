"""
Module Demo Singleton Cơ Bản

Module này chứa các hàm để demo hành vi Singleton cơ bản,
bao gồm định danh instance và chia sẻ state.
"""

from Source.singletons.basic_singleton import BasicSingleton
from Source.singletons.thread_safe_singleton import ThreadSafeSingleton


def print_header(title: str) -> None:
    """In header được format cho các phần demo."""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60 + "\n")


def demonstrate_instance_identity():
    """
    Demo rằng nhiều lần gọi trả về cùng một instance.

    Điều này cho thấy hành vi Singleton cốt lõi: chỉ có một instance tồn tại.
    """
    print_header("DEMO 1: Định Danh Instance")

    print("Tạo instance đầu tiên dùng BasicSingleton.get_instance()...")
    instance1 = BasicSingleton.get_instance()
    print(f"Instance 1 ID: {id(instance1)}")
    print(f"Instance 1: {instance1}\n")

    print("Tạo instance thứ hai dùng BasicSingleton.get_instance()...")
    instance2 = BasicSingleton.get_instance()
    print(f"Instance 2 ID: {id(instance2)}")
    print(f"Instance 2: {instance2}\n")

    print("Tạo instance thứ ba dùng BasicSingleton() trực tiếp...")
    instance3 = BasicSingleton()
    print(f"Instance 3 ID: {id(instance3)}")
    print(f"Instance 3: {instance3}\n")

    # Xác minh chúng đều giống nhau
    print("Xác minh:")
    print(f"  instance1 is instance2: {instance1 is instance2}")
    print(f"  instance2 is instance3: {instance2 is instance3}")
    print(f"  instance1 is instance3: {instance1 is instance3}")
    print(f"  Tất cả đều là cùng instance: {instance1 is instance2 is instance3}")

    print("\n✓ Kết quả: Cả ba biến đều tham chiếu đến CÙNG MỘT instance!")
    print("  Điều này chứng minh Singleton pattern đang hoạt động.\n")


def demonstrate_state_sharing():
    """
    Demo rằng thay đổi state được nhìn thấy qua tất cả các tham chiếu.

    Vì chỉ có một instance, tất cả tham chiếu đều thấy cùng một state.
    """
    print_header("DEMO 2: Chia Sẻ State")

    # Reset để bắt đầu mới
    BasicSingleton.reset_instance()

    print("Lấy tham chiếu đầu tiên đến Singleton...")
    ref1 = BasicSingleton.get_instance()
    info1 = ref1.get_instance_info()
    print(f"Số lần truy cập ban đầu: {info1['access_count']}\n")

    print("Lấy tham chiếu thứ hai đến Singleton...")
    ref2 = BasicSingleton.get_instance()
    info2 = ref2.get_instance_info()
    print(f"Số lần truy cập qua ref2: {info2['access_count']}")
    print("  (Chú ý nó tăng lên vì chúng ta gọi get_instance lần nữa)\n")

    print("Lấy tham chiếu thứ ba...")
    ref3 = BasicSingleton.get_instance()
    info3 = ref3.get_instance_info()
    print(f"Số lần truy cập qua ref3: {info3['access_count']}\n")

    print("Xác minh:")
    print(f"  ref1 access_count: {ref1.get_instance_info()['access_count']}")
    print(f"  ref2 access_count: {ref2.get_instance_info()['access_count']}")
    print(f"  ref3 access_count: {ref3.get_instance_info()['access_count']}")
    print(f"  Tất cả đều hiển thị cùng giá trị: {ref1.access_count == ref2.access_count == ref3.access_count}")

    print("\n✓ Kết quả: Tất cả tham chiếu đều thấy CÙNG MỘT state!")
    print("  Thay đổi state qua một tham chiếu được nhìn thấy qua tất cả các tham chiếu khác.\n")


def demonstrate_thread_safe_comparison():
    """
    So sánh BasicSingleton và ThreadSafeSingleton cạnh nhau.

    Cho thấy sự khác biệt về độ phức tạp implementation và tính năng.
    """
    print_header("DEMO 3: So Sánh Basic vs Thread-Safe")

    # Reset cả hai
    BasicSingleton.reset_instance()
    ThreadSafeSingleton.reset_instance()

    print("Tạo BasicSingleton instance:")
    basic = BasicSingleton.get_instance()
    basic_info = basic.get_instance_info()
    print(f"  Loại: {basic_info['class_name']}")
    print(f"  ID: {basic_info['instance_id']}")
    print(f"  Thread-safe: KHÔNG (không khuyến nghị cho production)\n")

    print("Tạo ThreadSafeSingleton instance:")
    thread_safe = ThreadSafeSingleton.get_instance()
    ts_info = thread_safe.get_instance_info()
    print(f"  Loại: {ts_info['class_name']}")
    print(f"  ID: {ts_info['instance_id']}")
    print(f"  Thread-safe: CÓ (khuyến nghị cho production)")
    print(f"  Tính năng bổ sung: Access logging, thống kê\n")

    print("Thống kê ThreadSafeSingleton:")
    stats = thread_safe.get_access_statistics()
    print(f"  Tổng số lần truy cập: {stats['total_accesses']}")
    print(f"  Số thread duy nhất: {stats['unique_threads']}")

    print("\n✓ Sự Khác Biệt Chính:")
    print("  BasicSingleton: Đơn giản, nhanh, nhưng KHÔNG thread-safe")
    print("  ThreadSafeSingleton: Phức tạp hơn, thread-safe, sẵn sàng cho production\n")


def run_all_basic_demos():
    """Chạy tất cả các demo cơ bản theo thứ tự."""
    print("\n")
    print("*" * 60)
    print("  DEMO CƠ BẢN VỀ SINGLETON")
    print("*" * 60)

    demonstrate_instance_identity()
    demonstrate_state_sharing()
    demonstrate_thread_safe_comparison()

    print("=" * 60)
    print("  Tất cả demo cơ bản đã hoàn thành thành công!")
    print("=" * 60)
    print()


if __name__ == "__main__":
    # Chạy demo khi module được thực thi trực tiếp
    run_all_basic_demos()
