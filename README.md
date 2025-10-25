# Dự án Minh họa Singleton Pattern

Dự án giáo dục minh họa Singleton Design Pattern trong Python với các ví dụ toàn diện, tài liệu và ứng dụng thực tế.

## Tổng quan

Dự án này cung cấp tài liệu học tập hoàn chỉnh để hiểu Singleton Design Pattern, bao gồm:

- **Nhiều Phương pháp Triển khai**: Singleton cơ bản, thread-safe và dựa trên metaclass
- **Ứng dụng Thực tế**: Quản lý kết nối database và xử lý cấu hình
- **Minh họa Chạy được**: Các ví dụ tương tác thể hiện hành vi của singleton
- **Tài liệu Toàn diện**: Lý thuyết, hướng dẫn triển khai và best practices
- **Ví dụ Testing**: Unit tests và integration tests cho singleton patterns

## Bắt đầu Nhanh

### Yêu cầu

- Python 3.8 trở lên
- Không cần dependencies bên ngoài cho chức năng cốt lõi

### Cài đặt

```bash
# Clone repository
git clone <repository-url>
cd bao_cao_mau_thiet_ke

# Tùy chọn: Cài đặt testing dependencies
pip install -r requirements.txt
```

### Chạy Minh họa

```bash
# Chạy tất cả minh họa
python Executable/run_all_demos.py

# Chạy từng minh họa riêng lẻ
python Executable/run_basic_demo.py
python Executable/run_threading_demo.py
python Executable/run_database_demo.py
```

## Cấu trúc Dự án

```
.
├── Source/              # Triển khai singleton cốt lõi
│   ├── singletons/      # Các triển khai pattern
│   ├── demos/           # Các module minh họa
│   └── utils/           # Các module tiện ích
├── Executable/          # Scripts minh họa chạy được
├── Database/            # Files và scripts database
│   └── scripts/         # Scripts khởi tạo DB
├── Doc/                 # Tài liệu toàn diện
│   └── diagrams/        # Sơ đồ UML và cấu trúc
├── tests/               # Ví dụ testing
└── README.md            # File này
```

## Lộ trình Học tập

1. **Bắt đầu Ở đây**: Đọc `Doc/README.md` để có phần giới thiệu toàn diện
2. **Hiểu Pattern**: Xem `Doc/singleton_pattern.md` cho lý thuyết
3. **Chạy Minh họa**: Thực thi scripts trong `Executable/` để thấy pattern hoạt động
4. **Nghiên cứu Triển khai**: Xem xét code trong `Source/singletons/`
5. **Đi Sâu**: Đọc `Doc/implementation_guide.md` để có giải thích chi tiết
6. **Thực hành**: Thử các bài tập trong `Doc/usage_guide.md`

## Tính năng

### Các Triển khai Singleton

- **BasicSingleton**: Triển khai cổ điển sử dụng method `__new__`
- **ThreadSafeSingleton**: Sẵn sàng cho production với đảm bảo thread-safety
- **MetaclassSingleton**: Cách tiếp cận nâng cao dựa trên metaclass
- **DatabaseManager**: Singleton thực tế cho connection pooling
- **ConfigManager**: Caching cấu hình với singleton pattern

### Minh họa

- Xác minh định danh instance
- Testing thread-safety với truy cập đồng thời
- Quản lý kết nối database
- Lợi ích của configuration caching
- So sánh hiệu năng

### Tài liệu

- Lý thuyết pattern và các trường hợp sử dụng
- Hướng dẫn triển khai từng bước
- Hướng dẫn sử dụng và best practices
- Sơ đồ UML
- Anti-patterns và các lỗi thường gặp

## Tài liệu

Tài liệu hoàn chỉnh có sẵn trong thư mục `Doc/`:

- **README.md**: Tổng quan dự án và thiết lập
- **singleton_pattern.md**: Lý thuyết và khái niệm pattern
- **implementation_guide.md**: Hướng dẫn triển khai chi tiết
- **usage_guide.md**: Hướng dẫn sử dụng và bài tập
- **references.md**: Tài liệu tham khảo bổ sung

## Testing

```bash
# Chạy tất cả tests
pytest tests/

# Chạy với output chi tiết
pytest -v tests/

# Chạy file test cụ thể
pytest tests/test_basic_singleton.py
```

## Yêu cầu Hệ thống

- Python 3.8+
- Tùy chọn: pytest để chạy tests

## Mục tiêu Giáo dục

Sau khi hoàn thành dự án này, bạn sẽ có thể:

1. Giải thích Singleton pattern là gì và khi nào nên sử dụng
2. Triển khai singleton patterns trong Python bằng các cách tiếp cận khác nhau
3. Hiểu các vấn đề về thread-safety đối với singletons
4. Áp dụng singleton pattern vào các tình huống thực tế
5. Test các triển khai singleton một cách hiệu quả
6. Nhận biết khi nào KHÔNG nên sử dụng singleton pattern

## Tiêu chí Thành công

- Tài liệu cho phép hiểu pattern trong < 15 phút
- Tất cả minh họa chạy không lỗi trong < 30 giây
- Ít nhất 3 triển khai singleton khác biệt được cung cấp
- Các singleton instances có thể xác minh qua output minh họa
- Tài liệu đầy đủ để tự tạo lại các ví dụ một cách độc lập

## Đóng góp

Đây là dự án giáo dục. Bạn có thể thoải mái:

- Nghiên cứu và học từ code
- Chỉnh sửa ví dụ cho mục đích học tập
- Tạo thêm các triển khai singleton
- Cải thiện tài liệu

## Giấy phép

[Chỉ định giấy phép của bạn ở đây]

## Tài liệu Bổ sung

Xem `Doc/references.md` để có links đến:

- Tài liệu Python
- Tài nguyên về Design Pattern
- Hướng dẫn về Threading và concurrency
- Các bài viết về Best Practice

## Nhận Trợ giúp

- Xem lại tài liệu toàn diện trong `Doc/`
- Kiểm tra comments trong các file source
- Nghiên cứu output của các minh họa
- Xem lại các ví dụ test để biết cách sử dụng

---

**Trạng thái**: Dự án minh họa giáo dục
**Ngôn ngữ**: Python 3.8+
**Pattern**: Singleton Design Pattern
**Mục đích**: Học tập và giáo dục
