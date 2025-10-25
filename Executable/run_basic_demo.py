#!/usr/bin/env python3
"""
Chương Trình Demo Singleton Cơ Bản

Script này chạy các demo về hành vi Singleton cơ bản, bao gồm:
- Xác minh định danh instance
- Chia sẻ state giữa các tham chiếu
- So sánh với implementation thread-safe

Chạy script này để thấy Singleton pattern hoạt động!
"""

import sys
from pathlib import Path

# Thêm project root vào path để enable import
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from Source.demos.demo_basic import run_all_basic_demos


def main():
    """Điểm khởi đầu chính cho demo Singleton cơ bản."""
    print("\n" + "=" * 70)
    print("  DEMO VỀ SINGLETON PATTERN - Hành Vi Cơ Bản")
    print("=" * 70)
    print("\nDemo này sẽ cho bạn thấy:")
    print("  • Singleton đảm bảo chỉ có một instance tồn tại như thế nào")
    print("  • State được chia sẻ giữa tất cả các tham chiếu như thế nào")
    print("  • Sự khác biệt giữa Singleton cơ bản và thread-safe")
    print("\nHãy theo dõi kỹ output để hiểu pattern!\n")

    input("Nhấn Enter để bắt đầu demo...")

    try:
        run_all_basic_demos()

        print("\n" + "=" * 70)
        print("  ĐIỂM CHÍNH CẦN GHI NHỚ")
        print("=" * 70)
        print("\n1. Mục Đích Singleton Pattern:")
        print("   → Đảm bảo chỉ có MỘT instance của một class tồn tại")
        print("   → Cung cấp quyền truy cập toàn cục đến instance đó\n")

        print("2. Định Danh Instance:")
        print("   → Tất cả biến tham chiếu đến Singleton đều trỏ đến cùng object")
        print("   → id(instance1) == id(instance2) == id(instance3)\n")

        print("3. Chia Sẻ State:")
        print("   → Thay đổi state của Singleton được thấy ở mọi nơi")
        print("   → Không cần truyền instance như một parameter\n")

        print("4. Thread Safety:")
        print("   → BasicSingleton: Đơn giản nhưng KHÔNG thread-safe")
        print("   → ThreadSafeSingleton: Phức tạp hơn nhưng sẵn sàng cho production\n")

        print("=" * 70)
        print("\nBước Tiếp Theo:")
        print("  • Chạy 'python Executable/run_threading_demo.py' cho demo về thread-safety")
        print("  • Đọc 'Doc/singleton_pattern.md' để hiểu chi tiết")
        print("  • Nghiên cứu source code trong thư mục 'Source/singletons/'")
        print("\n")

    except Exception as e:
        print(f"\n✗ Lỗi khi chạy demo: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
