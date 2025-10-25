#!/usr/bin/env python3
"""
Chương Trình Chạy Demo Tổng Hợp

Script này chạy TẤT CẢ các demo về Singleton pattern theo thứ tự:
1. Hành vi Singleton cơ bản
2. Demo về thread-safety
3. Tích hợp Database (khi có sẵn)

Đây là điểm khởi đầu được khuyến nghị để học về Singleton pattern!
"""

import sys
import time
from pathlib import Path

# Thêm project root vào path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from Source.demos.demo_basic import run_all_basic_demos
from Source.demos.demo_threading import run_all_threading_demos
from Source.demos.demo_database import run_all_database_demos


def print_section_separator(title: str):
    """In ra dòng phân cách trực quan giữa các phần demo."""
    print("\n\n")
    print("#" * 70)
    print(f"  {title}")
    print("#" * 70)
    print("\n")


def main():
    """Điểm khởi đầu chính - chạy tất cả các demo."""
    print("\n" + "=" * 70)
    print("  DỰ ÁN DEMO VỀ SINGLETON PATTERN")
    print("  Bộ Demo Hoàn Chỉnh")
    print("=" * 70)
    print("\nChào mừng! Demo này sẽ dạy bạn về Singleton")
    print("design pattern thông qua các ví dụ thực tế và kịch bản đồng thời.")
    print("\nBạn sẽ học được:")
    print("  ✓ Singleton pattern là gì và cách nó hoạt động")
    print("  ✓ Cách implement Singleton trong Python")
    print("  ✓ Tại sao thread-safety quan trọng")
    print("  ✓ Khi nào nên dùng (và KHÔNG nên dùng) Singleton")
    print("\nThời gian ước tính: 3-5 phút")
    print("\n" + "=" * 70 + "\n")

    input("Nhấn Enter để bắt đầu các demo...")

    start_time = time.time()

    try:
        # Phần 1: Demo Cơ Bản
        print_section_separator("PHẦN 1: HÀNH VI SINGLETON CƠ BẢN")
        run_all_basic_demos()

        input("\nNhấn Enter để tiếp tục các demo về thread-safety...")

        # Phần 2: Demo về Threading
        print_section_separator("PHẦN 2: DEMO VỀ THREAD-SAFETY")
        run_all_threading_demos()

        input("\nNhấn Enter để tiếp tục demo về Database integration...")

        # Phần 3: Demo về Database
        print_section_separator("PHẦN 3: DEMO VỀ DATABASE INTEGRATION")
        run_all_database_demos()

        # Tổng Kết Cuối
        elapsed_time = time.time() - start_time

        print("\n\n")
        print("=" * 70)
        print("  DEMO HOÀN TẤT!")
        print("=" * 70)
        print(f"\nTổng thời gian: {elapsed_time:.2f} giây")
        print("\nBạn đã học được:")
        print("  ✓ Singleton đảm bảo chỉ có một instance tồn tại")
        print("  ✓ Tất cả các tham chiếu trỏ đến cùng một object")
        print("  ✓ State được chia sẻ trong toàn bộ ứng dụng")
        print("  ✓ Implementation thread-safe ngăn chặn race condition")
        print("  ✓ Double-checked locking giảm thiểu performance overhead")
        print("  ✓ Ứng dụng thực tế: quản lý database connection")

        print("\n" + "=" * 70)
        print("  BƯỚC TIẾP THEO?")
        print("=" * 70)
        print("\n1. Đọc Tài Liệu:")
        print("   Bắt đầu với: Doc/README.md")
        print("   Sau đó đọc: Doc/singleton_pattern.md")

        print("\n2. Nghiên Cứu Source Code:")
        print("   Cơ bản: Source/singletons/basic_singleton.py")
        print("   Thread-safe: Source/singletons/thread_safe_singleton.py")
        print("   Database: Source/singletons/database_manager.py")
        print("   Metaclass: Source/singletons/metaclass_singleton.py")

        print("\n3. Thử Các Bài Tập:")
        print("   Xem: Doc/usage_guide.md")

        print("\n4. Thử Nghiệm:")
        print("   • Sửa đổi code và xem điều gì xảy ra")
        print("   • Implement class Singleton của riêng bạn")
        print("   • Thử phá vỡ thread-safety (xóa lock)")

        print("\n" + "=" * 70)
        print("\nCảm ơn bạn đã hoàn thành các demo về Singleton Pattern!")
        print("Chúc bạn code vui vẻ! 🚀\n")

    except KeyboardInterrupt:
        print("\n\nDemo bị gián đoạn bởi người dùng.")
        return 130

    except Exception as e:
        print(f"\n✗ Lỗi khi chạy demo: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
