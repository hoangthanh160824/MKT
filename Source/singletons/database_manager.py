"""
Database Manager Singleton - Ví dụ Thực tế

Module này demo về ứng dụng thực tế của Singleton pattern:
quản lý kết nối database để đảm bảo chỉ có MỘT connection pool tồn tại.

Use Case:
- Tránh tạo nhiều database connection (lãng phí tài nguyên)
- Quản lý connection pool tập trung
- Thread-safe cho môi trường multi-threaded
"""

import sqlite3
import threading
from datetime import datetime
from typing import Optional, List, Dict, Any
from pathlib import Path


class DatabaseManager:
    """
    Singleton Database Manager sử dụng SQLite.

    Đảm bảo chỉ có MỘT instance quản lý database connection trong toàn bộ ứng dụng.
    Điều này quan trọng vì:
    - SQLite có hạn chế về concurrent writes
    - Tránh lãng phí tài nguyên với nhiều connection
    - Dễ dàng quản lý transaction

    Thread Safety: ✅ THREAD-SAFE
        Sử dụng double-checked locking và connection threading
    """

    # Class variables
    _instance: Optional['DatabaseManager'] = None
    _lock: threading.Lock = threading.Lock()

    def __new__(cls, db_path: str = None):
        """
        Tạo hoặc trả về DatabaseManager instance duy nhất.

        Args:
            db_path: Đường dẫn đến file database SQLite
                    Chỉ được sử dụng khi tạo instance lần đầu
        """
        # Double-checked locking
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance

    def __init__(self, db_path: str = None):
        """
        Khởi tạo database connection.

        Args:
            db_path: Đường dẫn đến SQLite database file
        """
        # Chỉ khởi tạo một lần
        if self._initialized:
            return

        if db_path is None:
            # Default database path
            project_root = Path(__file__).parent.parent.parent
            db_path = project_root / "Database" / "singleton_demo.db"

        self.db_path = str(db_path)
        self.connection: Optional[sqlite3.Connection] = None
        self.created_at = datetime.now()
        self.query_count = 0
        self.access_log: List[Dict[str, Any]] = []

        # Tạo connection
        self._connect()
        self._initialized = True

    def _connect(self):
        """Tạo kết nối đến database."""
        try:
            self.connection = sqlite3.connect(
                self.db_path,
                check_same_thread=False  # Cho phép sử dụng từ nhiều thread
            )
            self.connection.row_factory = sqlite3.Row  # Trả về dict-like rows
            print(f"✓ Đã kết nối đến database: {self.db_path}")
        except sqlite3.Error as e:
            print(f"✗ Lỗi kết nối database: {e}")
            raise

    @classmethod
    def get_instance(cls, db_path: str = None) -> 'DatabaseManager':
        """
        Lấy DatabaseManager instance (thread-safe).

        Args:
            db_path: Đường dẫn database (chỉ dùng lần đầu)

        Returns:
            DatabaseManager instance duy nhất
        """
        if cls._instance is None:
            cls._instance = cls(db_path)
        return cls._instance

    @classmethod
    def reset_instance(cls) -> None:
        """
        Reset instance (CHỈ cho testing).

        CẢNH BÁO: Đóng connection hiện tại và reset instance.
        """
        with cls._lock:
            if cls._instance is not None and cls._instance.connection:
                cls._instance.connection.close()
            cls._instance = None

    def execute_query(self, query: str, params: tuple = ()) -> List[sqlite3.Row]:
        """
        Thực thi SELECT query.

        Args:
            query: SQL SELECT statement
            params: Query parameters (để tránh SQL injection)

        Returns:
            List of rows (dict-like objects)
        """
        with self._lock:
            self.query_count += 1
            self.access_log.append({
                'timestamp': datetime.now(),
                'query_type': 'SELECT',
                'thread_id': threading.current_thread().ident
            })

            cursor = self.connection.cursor()
            cursor.execute(query, params)
            results = cursor.fetchall()
            cursor.close()
            return results

    def execute_update(self, query: str, params: tuple = ()) -> int:
        """
        Thực thi INSERT/UPDATE/DELETE query.

        Args:
            query: SQL statement
            params: Query parameters

        Returns:
            Số rows bị ảnh hưởng
        """
        with self._lock:
            self.query_count += 1
            self.access_log.append({
                'timestamp': datetime.now(),
                'query_type': 'UPDATE',
                'thread_id': threading.current_thread().ident
            })

            cursor = self.connection.cursor()
            cursor.execute(query, params)
            self.connection.commit()
            affected_rows = cursor.rowcount
            cursor.close()
            return affected_rows

    def execute_script(self, script: str) -> None:
        """
        Thực thi SQL script (nhiều statements).

        Args:
            script: Multi-statement SQL script
        """
        with self._lock:
            cursor = self.connection.cursor()
            cursor.executescript(script)
            self.connection.commit()
            cursor.close()

    def get_statistics(self) -> Dict[str, Any]:
        """
        Lấy thống kê về database usage.

        Returns:
            Dictionary chứa thống kê
        """
        with self._lock:
            unique_threads = len(set(
                log['thread_id'] for log in self.access_log
            ))

            return {
                'instance_id': id(self),
                'db_path': self.db_path,
                'created_at': self.created_at.isoformat(),
                'total_queries': self.query_count,
                'unique_threads': unique_threads,
                'connection_alive': self.connection is not None
            }

    def close(self):
        """Đóng database connection."""
        if self.connection:
            self.connection.close()
            self.connection = None
            print("✓ Đã đóng database connection")

    def __str__(self) -> str:
        """String representation."""
        return f"DatabaseManager(db={Path(self.db_path).name}, queries={self.query_count})"

    def __repr__(self) -> str:
        """Detailed representation."""
        return f"DatabaseManager(db_path={self.db_path}, queries={self.query_count})"


# Module-level convenience function
def get_database_manager(db_path: str = None) -> DatabaseManager:
    """
    Hàm tiện ích cấp module để lấy DatabaseManager instance.

    Args:
        db_path: Đường dẫn đến database file

    Returns:
        DatabaseManager singleton instance
    """
    return DatabaseManager.get_instance(db_path)


if __name__ == "__main__":
    # Self-test
    print("DatabaseManager Self-Test")
    print("=" * 50)

    # Test: Singleton behavior
    db1 = DatabaseManager.get_instance()
    db2 = DatabaseManager.get_instance()

    print(f"Instance 1: {id(db1)}")
    print(f"Instance 2: {id(db2)}")
    print(f"Cùng instance: {id(db1) == id(db2)}")

    print(f"\nThống kê: {db1.get_statistics()}")

    print("\n✓ DatabaseManager hoạt động đúng")
