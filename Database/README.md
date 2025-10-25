# Database - Ứng Dụng Thực Tế của Singleton Pattern

Thư mục này chứa database SQLite và scripts demo về cách sử dụng Singleton pattern để quản lý database connection.

## 📁 Cấu Trúc

```
Database/
├── README.md                    # File này
├── init_database.sql            # Schema database
├── sample_data.sql              # Dữ liệu mẫu
├── singleton_demo.db            # SQLite database file (được tạo tự động)
└── scripts/
    └── setup_database.py        # Script khởi tạo database
```

## 🎯 Tại Sao Dùng Singleton cho Database?

### Vấn Đề
Khi làm việc với database, việc tạo nhiều connection có thể gây ra:
- ❌ Lãng phí tài nguyên hệ thống (memory, file descriptors)
- ❌ Conflict khi ghi dữ liệu (đặc biệt với SQLite)
- ❌ Khó quản lý transaction
- ❌ Performance giảm do quá nhiều connection

### Giải Pháp: DatabaseManager Singleton
✅ **Đảm bảo chỉ có MỘT database connection** trong toàn bộ ứng dụng
✅ **Thread-safe** - an toàn khi nhiều thread truy cập
✅ **Quản lý tập trung** - dễ dàng theo dõi và debug
✅ **Tiết kiệm tài nguyên** - không tạo connection dư thừa

## 🚀 Cách Sử Dụng

### 1. Khởi tạo Database (Lần đầu tiên)

```bash
python Database/scripts/setup_database.py
```

Script này sẽ:
- Tạo file `singleton_demo.db`
- Tạo các bảng (users, access_logs, config)
- Insert sample data

### 2. Chạy Demo

```bash
# Demo database riêng
python Executable/run_database_demo.py

# Hoặc chạy tất cả demo (bao gồm database)
python Executable/run_all_demos.py
```

### 3. Sử Dụng trong Code

```python
from Source.singletons.database_manager import DatabaseManager

# Lấy DatabaseManager instance (luôn là cùng một instance)
db = DatabaseManager.get_instance()

# SELECT query
users = db.execute_query("SELECT * FROM users WHERE id = ?", (1,))

# INSERT/UPDATE query
db.execute_update(
    "INSERT INTO users (username, email) VALUES (?, ?)",
    ("new_user", "new@example.com")
)

# Lấy thống kê
stats = db.get_statistics()
print(f"Total queries: {stats['total_queries']}")
```

## 📊 Database Schema

### Bảng `users`
Lưu thông tin người dùng
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    email TEXT NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP
);
```

### Bảng `access_logs`
Log các lần truy cập database
```sql
CREATE TABLE access_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    action TEXT NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    thread_id INTEGER,
    FOREIGN KEY (user_id) REFERENCES users (id)
);
```

### Bảng `config`
Lưu cấu hình hệ thống
```sql
CREATE TABLE config (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## 💡 Ví Dụ Use Cases Thực Tế

### 1. Web Application
```python
# Trong Flask/Django app
db = DatabaseManager.get_instance()

@app.route('/users')
def get_users():
    users = db.execute_query("SELECT * FROM users")
    return jsonify(users)
```

### 2. Multi-threaded Application
```python
import threading

def worker():
    # Mỗi thread dùng cùng một database connection
    db = DatabaseManager.get_instance()
    results = db.execute_query("SELECT * FROM users")
    # Process results...

# Tất cả thread đều an toàn
threads = [threading.Thread(target=worker) for _ in range(10)]
```

### 3. Background Jobs
```python
# Cron job hoặc background task
db = DatabaseManager.get_instance()
db.execute_update("UPDATE users SET status = 'active' WHERE last_login > ?", ...)
```

## 🔍 Các Tính Năng

### Thread-Safe
- Sử dụng Double-Checked Locking
- An toàn với concurrent access
- Không có race condition

### Query Logging
- Tự động log tất cả query
- Theo dõi thread ID
- Thống kê usage

### Connection Management
- Tự động tạo connection khi cần
- Reuse connection cho hiệu quả
- Đóng connection đúng cách

## 📚 Học Thêm

- `Source/singletons/database_manager.py` - Implementation code
- `Source/demos/demo_database.py` - Demo chi tiết
- `Executable/run_database_demo.py` - Chương trình demo

## ⚠️ Lưu Ý

1. **SQLite Limitations**: SQLite có hạn chế về concurrent writes. DatabaseManager Singleton giúp quản lý điều này.

2. **Testing**: Khi test, sử dụng `DatabaseManager.reset_instance()` để reset state giữa các test.

3. **Production**: Đối với production app lớn, cân nhắc dùng connection pool thay vì single connection.

## 🎓 Bài Tập

1. **Cơ bản**: Thêm method để lấy user theo username
2. **Trung bình**: Implement transaction management (begin, commit, rollback)
3. **Nâng cao**: Tạo connection pool với số lượng connection giới hạn

---

**Tóm lại**: DatabaseManager Singleton là ví dụ hoàn hảo về cách áp dụng design pattern vào bài toán thực tế!
