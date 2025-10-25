#!/usr/bin/env python3
"""
Chương Trình Demo Database

Script này demo về ứng dụng thực tế của Singleton pattern:
quản lý database connection với SQLite.

Chạy script này để thấy cách DatabaseManager Singleton hoạt động!
"""

import sys
from pathlib import Path

# Thêm project root vào path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from Source.demos.demo_database import run_all_database_demos


def main():
    """Điểm khởi đầu chính cho demo database."""
    print("\n" + "=" * 70)
    print("  DEMO VỀ SINGLETON PATTERN - Database Integration")
    print("=" * 70)
    print("\nDemo này sẽ cho bạn thấy:")
    print("  • Cách Singleton quản lý database connection")
    print("  • Lợi ích của việc có một connection duy nhất")
    print("  • Thread-safety khi truy cập database đồng thời")
    print("  • Các thao tác database thực tế (CRUD)")
    print("\nĐảm bảo bạn đã chạy Database/scripts/setup_database.py trước!\n")

    response = input("Nhấn Enter để bắt đầu demo (hoặc 's' để setup database trước)...")

    if response.lower() == 's':
        print("\nĐang chạy setup database...")
        try:
            from Database.scripts.setup_database import setup_database
            setup_database()
            print("\n")
            input("Nhấn Enter để tiếp tục demo...")
        except Exception as e:
            print(f"\n✗ Lỗi setup database: {e}")
            print("Vui lòng chạy: python Database/scripts/setup_database.py")
            return 1

    try:
        run_all_database_demos()

        print("\n" + "=" * 70)
        print("  ĐIỂM CHÍNH CẦN GHI NHỚ")
        print("=" * 70)
        print("\n1. Tại Sao Dùng Singleton cho Database:")
        print("   → Đảm bảo chỉ có MỘT connection pool")
        print("   → Tránh lãng phí tài nguyên hệ thống")
        print("   → Quản lý transaction tập trung\n")

        print("2. Thread-Safety:")
        print("   → DatabaseManager an toàn với nhiều thread")
        print("   → Sử dụng double-checked locking")
        print("   → Connection có thể dùng từ bất kỳ thread nào\n")

        print("3. Use Cases Thực Tế:")
        print("   → Connection pool management")
        print("   → Configuration management")
        print("   → Cache management")
        print("   → Logger với file output\n")

        print("=" * 70)
        print("\nBước Tiếp Theo:")
        print("  • Xem source code: Source/singletons/database_manager.py")
        print("  • Thử chỉnh sửa và chạy lại demo")
        print("  • Tạo database manager của riêng bạn")
        print("\n")

    except Exception as e:
        print(f"\n✗ Lỗi khi chạy demo: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
