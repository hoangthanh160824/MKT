#!/usr/bin/env python3
"""
Chương Trình Demo về Threading

Script này demo về thread-safety của các implementation Singleton
bằng cách tạo nhiều thread đồng thời truy cập Singleton.

Chạy script này để thấy ThreadSafeSingleton xử lý truy cập đồng thời như thế nào!
"""

import sys
from pathlib import Path

# Thêm project root vào path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from Source.demos.demo_threading import run_all_threading_demos


def main():
    """Điểm khởi đầu chính cho demo về threading."""
    print("\n" + "=" * 70)
    print("  DEMO VỀ SINGLETON PATTERN - Thread Safety")
    print("=" * 70)
    print("\nDemo này sẽ cho bạn thấy:")
    print("  • Nhiều thread có thể truy cập cùng một Singleton một cách an toàn như thế nào")
    print("  • Tầm quan trọng của implementation thread-safe")
    print("  • Đặc điểm về performance của Singleton thread-safe")
    print("\nBạn sẽ thấy output từ nhiều thread chạy đồng thời!\n")

    input("Nhấn Enter để bắt đầu demo về threading...")

    try:
        run_all_threading_demos()

        print("\n" + "=" * 70)
        print("  ĐIỂM CHÍNH CẦN GHI NHỚ")
        print("=" * 70)
        print("\n1. Thread Safety Rất Quan Trọng:")
        print("   → Không có locking đúng cách, nhiều instance có thể được tạo ra")
        print("   → Race condition xảy ra khi các thread truy cập đồng thời\n")

        print("2. Double-Checked Locking:")
        print("   → Kiểm tra lần 1: Đường đi nhanh khi instance tồn tại (không lock)")
        print("   → Acquire lock: Chỉ khi instance chưa tồn tại")
        print("   → Kiểm tra lần 2: Ngăn chặn race condition giữa các thread\n")

        print("3. Performance:")
        print("   → Sau lần tạo đầu tiên, truy cập cực kỳ nhanh")
        print("   → Lock overhead chỉ ở lần tạo đầu tiên")
        print("   → Phù hợp cho môi trường production\n")

        print("4. Khi Nào Nên Dùng:")
        print("   → Luôn dùng ThreadSafeSingleton trong production")
        print("   → BasicSingleton chỉ cho ứng dụng single-thread hoặc học tập\n")

        print("=" * 70)
        print("\nBước Tiếp Theo:")
        print("  • Nghiên cứu 'Source/singletons/thread_safe_singleton.py'")
        print("  • Đọc về double-checked locking trong Doc/implementation_guide.md")
        print("  • Thử chạy với số lượng thread khác nhau\n")

    except Exception as e:
        print(f"\n✗ Lỗi khi chạy demo: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
