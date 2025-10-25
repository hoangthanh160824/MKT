#!/usr/bin/env python3
"""
Script Khởi tạo Database

Script này tạo và populate database SQLite cho demo Singleton pattern.
"""

import sys
from pathlib import Path

# Thêm project root vào path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from Source.singletons.database_manager import DatabaseManager


def setup_database():
    """Khởi tạo database với schema và sample data."""
    print("=" * 60)
    print("  KHỞI TẠO DATABASE CHO DEMO SINGLETON")
    print("=" * 60)

    # Lấy DatabaseManager instance
    db_manager = DatabaseManager.get_instance()
    print(f"\n✓ DatabaseManager instance: {id(db_manager)}")
    print(f"  Database path: {db_manager.db_path}\n")

    # Đọc và thực thi schema
    schema_file = Path(__file__).parent.parent / "init_database.sql"
    print(f"Đang tạo schema từ: {schema_file.name}")

    with open(schema_file, 'r', encoding='utf-8') as f:
        schema_sql = f.read()

    db_manager.execute_script(schema_sql)
    print("✓ Đã tạo schema thành công\n")

    # Đọc và thực thi sample data
    data_file = Path(__file__).parent.parent / "sample_data.sql"
    print(f"Đang insert sample data từ: {data_file.name}")

    with open(data_file, 'r', encoding='utf-8') as f:
        data_sql = f.read()

    try:
        db_manager.execute_script(data_sql)
        print("✓ Đã insert sample data thành công\n")
    except Exception as e:
        print(f"⚠ Lưu ý: {e}")
        print("  (Data có thể đã tồn tại từ trước)\n")

    # Xác minh data
    print("Xác minh database:")

    users = db_manager.execute_query("SELECT COUNT(*) as count FROM users")
    print(f"  - Số users: {users[0]['count']}")

    configs = db_manager.execute_query("SELECT COUNT(*) as count FROM config")
    print(f"  - Số config entries: {configs[0]['count']}")

    logs = db_manager.execute_query("SELECT COUNT(*) as count FROM access_logs")
    print(f"  - Số access logs: {logs[0]['count']}")

    # Hiển thị một số sample data
    print("\nSample Users:")
    sample_users = db_manager.execute_query(
        "SELECT username, email FROM users LIMIT 3"
    )
    for user in sample_users:
        print(f"  - {user['username']}: {user['email']}")

    # Thống kê
    print("\n" + "=" * 60)
    print("  THỐNG KÊ DATABASE MANAGER")
    print("=" * 60)
    stats = db_manager.get_statistics()
    for key, value in stats.items():
        print(f"  {key}: {value}")

    print("\n✓ Database đã sẵn sàng để sử dụng!")
    print("=" * 60)


if __name__ == "__main__":
    setup_database()
