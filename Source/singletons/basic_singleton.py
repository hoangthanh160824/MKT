"""
Implementation Singleton Cơ Bản

Module này demo về classic Singleton pattern sử dụng phương thức __new__ của Python.
Đây là cách đơn giản nhất để implement Singleton, nhưng KHÔNG thread-safe.

Dùng implementation này cho:
- Mục đích học tập để hiểu khái niệm cốt lõi
- Ứng dụng single-threaded
- Trường hợp thread-safety được đảm bảo bởi phương tiện bên ngoài

KHÔNG dùng cho:
- Ứng dụng multi-threaded
- Code production mà không phân tích thread-safety
"""

from datetime import datetime
from typing import Optional


class BasicSingleton:
    """
    Classic Singleton implementation sử dụng phương thức __new__.

    Implementation này đảm bảo chỉ có một instance tồn tại bằng cách kiểm soát
    việc tạo object ở cấp độ __new__. Phương thức __new__ được gọi
    trước __init__ và chịu trách nhiệm tạo instance thực tế.

    Pattern:
    1. Lưu single instance như một class variable (_instance)
    2. Override __new__ để kiểm tra xem instance đã tồn tại chưa
    3. Nếu instance tồn tại, trả về nó; nếu không thì tạo mới
    4. Cung cấp class method get_instance() để truy cập tường minh

    Attributes:
        _instance: Class variable lưu trữ Singleton instance
        created_at: Timestamp khi instance được tạo
        access_count: Counter theo dõi số lần instance được truy cập

    Thread Safety: ❌ KHÔNG thread-safe
        Nhiều thread gọi get_instance() đồng thời có thể tạo ra
        nhiều instance trước khi bất kỳ thread nào lưu nó vào _instance.
    """

    # Class variable để lưu trữ single instance
    _instance: Optional['BasicSingleton'] = None

    def __new__(cls):
        """
        Kiểm soát việc tạo instance.

        Phương thức này được gọi TRƯỚC __init__ và chịu trách nhiệm
        thực sự tạo ra instance object. Bằng cách override nó, chúng ta có thể
        ngăn chặn nhiều instance được tạo ra.

        Returns:
            Singleton instance (đã tồn tại hoặc mới tạo)

        Cách hoạt động:
        1. Kiểm tra xem _instance đã tồn tại chưa
        2. Nếu có, trả về instance hiện tại
        3. Nếu chưa, gọi parent __new__ để tạo instance và lưu trữ nó
        """
        if cls._instance is None:
            # Tạo instance mới sử dụng parent class __new__
            cls._instance = super().__new__(cls)
            # Khởi tạo instance attributes
            cls._instance.created_at = datetime.now()
            cls._instance.access_count = 0
        return cls._instance

    @classmethod
    def get_instance(cls) -> 'BasicSingleton':
        """
        Lấy Singleton instance (phương thức truy cập ưu tiên).

        Đây là cách được khuyến nghị để truy cập Singleton instance.
        Sử dụng class method làm cho Singleton pattern rõ ràng và
        cung cấp API rõ ràng.

        Returns:
            Singleton instance

        Example:
            >>> singleton1 = BasicSingleton.get_instance()
            >>> singleton2 = BasicSingleton.get_instance()
            >>> assert id(singleton1) == id(singleton2)  # Cùng một instance!
        """
        if cls._instance is None:
            cls._instance = cls()
        cls._instance.access_count += 1
        return cls._instance

    @classmethod
    def reset_instance(cls) -> None:
        """
        Reset Singleton instance (chỉ cho mục đích testing).

        CẢNH BÁO: Phương thức này CHỈ nên được dùng trong test để reset state
        giữa các test case. Đừng bao giờ dùng trong code production.

        Post-condition:
            _instance được set thành None
            Lần gọi get_instance() tiếp theo sẽ tạo instance mới
        """
        cls._instance = None

    def get_instance_info(self) -> dict:
        """
        Lấy thông tin về Singleton instance này.

        Returns:
            Dictionary chứa:
                - instance_id: ID duy nhất của instance này (qua id())
                - created_at: Khi nào instance được tạo
                - access_count: Số lần get_instance() được gọi
                - class_name: Tên của Singleton class

        Example:
            >>> singleton = BasicSingleton.get_instance()
            >>> info = singleton.get_instance_info()
            >>> print(f"Instance ID: {info['instance_id']}")
        """
        return {
            'instance_id': id(self),
            'created_at': self.created_at.isoformat(),
            'access_count': self.access_count,
            'class_name': self.__class__.__name__
        }

    def __str__(self) -> str:
        """String representation của Singleton."""
        return f"BasicSingleton(id={id(self)}, access_count={self.access_count})"

    def __repr__(self) -> str:
        """Detailed representation của Singleton."""
        return (f"BasicSingleton(id={id(self)}, "
                f"created_at={self.created_at.isoformat()}, "
                f"access_count={self.access_count})")


# Hàm tiện ích ở cấp module
def get_basic_singleton() -> BasicSingleton:
    """
    Hàm cấp module để lấy Singleton instance.

    Điều này chứng minh rằng Singleton có thể được truy cập ở cấp module,
    làm cho chúng tương tự như biến cấp module nhưng với lazy initialization.

    Returns:
        BasicSingleton instance
    """
    return BasicSingleton.get_instance()


if __name__ == "__main__":
    # Self-test nhanh
    print("BasicSingleton Self-Test")
    print("=" * 50)

    # Test 1: Nhiều lần gọi trả về cùng instance
    s1 = BasicSingleton.get_instance()
    s2 = BasicSingleton.get_instance()
    s3 = BasicSingleton()

    print(f"Instance 1 ID: {id(s1)}")
    print(f"Instance 2 ID: {id(s2)}")
    print(f"Instance 3 ID: {id(s3)}")
    print(f"Tất cả đều là cùng instance: {id(s1) == id(s2) == id(s3)}")

    # Test 2: Thông tin instance
    print(f"\nThông tin Instance: {s1.get_instance_info()}")

    print("\n✓ BasicSingleton hoạt động đúng (single-threaded)")
