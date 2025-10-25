# BÁO CÁO: MẪU THIẾT KẾ SINGLETON TRONG PYTHON
## (Singleton Design Pattern in Python)

**Người thực hiện**: [Điền tên sinh viên]
**Ngày**: 2025-10-25
**Mục đích**: Tài liệu học tập và nghiên cứu về mẫu thiết kế Singleton

---

## MỤC LỤC

### [PHẦN I: TỔNG QUAN VÀ LÝ THUYẾT](#phần-i-tổng-quan-và-lý-thuyết-1)

#### [Chương 1: Giới thiệu về Mẫu Singleton](#chương-1-giới-thiệu-về-mẫu-singleton-1)
- [1.1: Singleton là gì?](#11-singleton-là-gì)
- [1.2: Khi nào nên sử dụng Singleton](#12-khi-nào-nên-sử-dụng-singleton)

#### [Chương 2: Lợi ích, Hạn chế và Trường hợp Sử dụng](#chương-2-lợi-ích-hạn-chế-và-trường-hợp-sử-dụng-1)
- [2.1: Lợi ích và Hạn chế](#21-lợi-ích-và-hạn-chế)
- [2.2: Các trường hợp sử dụng phổ biến](#22-các-trường-hợp-sử-dụng-phổ-biến)
- [2.3: Các Phản-mẫu và Cạm bẫy](#23-các-phản-mẫu-và-cạm-bẫy)
- [2.4: Các Lựa chọn Thay thế](#24-các-lựa-chọn-thay-thế)

### [PHẦN II: TRIỂN KHAI VÀ THỰC HÀNH](#phần-ii-triển-khai-và-thực-hành-1)

#### [Chương 3: Các Phương pháp Triển khai](#chương-3-các-phương-pháp-triển-khai-1)
- [3.1: Singleton Cơ bản](#31-singleton-cơ-bản)
- [3.2: Singleton An toàn Luồng](#32-singleton-an-toàn-luồng)
- [3.3: Singleton dùng Metaclass](#33-singleton-dùng-metaclass)
- [3.4: Singleton Cấp Module](#34-singleton-cấp-module)
- [3.5: Kiểm thử Singleton](#35-kiểm-thử-singleton)

#### [Chương 4: Hướng dẫn Sử dụng và Thực hành Tốt nhất](#chương-4-hướng-dẫn-sử-dụng-và-thực-hành-tốt-nhất-1)
- [4.1: Chạy các Demo](#41-chạy-các-demo)
- [4.2: Lựa chọn Phương pháp Triển khai Phù hợp](#42-lựa-chọn-phương-pháp-triển-khai-phù-hợp)
- [4.3: Các Thực hành Tốt nhất](#43-các-thực-hành-tốt-nhất)
- [4.4: Các Cạm bẫy Phổ biến](#44-các-cạm-bẫy-phổ-biến)
- [4.5: Bài tập Thực hành](#45-bài-tập-thực-hành)

### [PHẦN III: TÀI LIỆU THAM KHẢO VÀ HƯỚNG DẪN](#phần-iii-tài-liệu-tham-khảo-và-hướng-dẫn-1)

#### [Chương 5: Điều hướng Tài liệu và Lộ trình Học tập](#chương-5-điều-hướng-tài-liệu-và-lộ-trình-học-tập-1)
- [5.1: Tổng quan Tài liệu](#51-tổng-quan-tài-liệu)
- [5.2: Điều hướng Nhanh theo Trình độ](#52-điều-hướng-nhanh-theo-trình-độ)
- [5.3: Mục tiêu Học tập](#53-mục-tiêu-học-tập)
- [5.4: Tham khảo Cấu trúc Dự án](#54-tham-khảo-cấu-trúc-dự-án)
- [5.5: Cách Sử dụng Tài liệu này](#55-cách-sử-dụng-tài-liệu-này)

#### [Chương 6: Tài liệu Tham khảo và Nguồn học thêm](#chương-6-tài-liệu-tham-khảo-và-nguồn-học-thêm-1)
- [6.1: Tài liệu Chính thức](#61-tài-liệu-chính-thức)
- [6.2: Sách về Mẫu Thiết kế](#62-sách-về-mẫu-thiết-kế)
- [6.3: Tài nguyên Trực tuyến](#63-tài-nguyên-trực-tuyến)
- [6.4: An toàn Luồng](#64-an-toàn-luồng)
- [6.5: Các Mẫu Thay thế](#65-các-mẫu-thay-thế)
- [6.6: Tài nguyên Kiểm thử](#66-tài-nguyên-kiểm-thử)

### [PHỤ LỤC A: SƠ ĐỒ VÀ MINH HỌA](#phụ-lục-sơ-đồ-và-minh-họa-1)
- [Hình A.1: Sơ đồ lớp UML của Singleton](#hình-a1-sơ-đồ-lớp-uml-của-singleton)
- [Hình A.2: Sơ đồ tuần tự của Singleton an toàn luồng](#hình-a2-sơ-đồ-tuần-tự-của-singleton-an-toàn-luồng)
- [Hình A.3: Sơ đồ cấu trúc dự án](#hình-a3-sơ-đồ-cấu-trúc-dự-án)

### [PHỤ LỤC B: BẢN THUẬT NGỮ](#phụ-lục-b-bản-thuật-ngữ-glossary)
- [Thuật ngữ Tiếng Việt - Tiếng Anh](#thuật-ngữ-tiếng-việt---tiếng-anh)
- [Các Cụm từ Quan trọng](#các-cụm-từ-quan-trọng)
- [Ghi chú về Thuật ngữ](#ghi-chú-về-thuật-ngữ)

---

# PHẦN I: TỔNG QUAN VÀ LÝ THUYẾT

## Chương 1: Giới thiệu về Mẫu Singleton

### 1.1: Singleton là gì?

#### Định nghĩa

**Mẫu Singleton (Singleton Pattern)** là một mẫu thiết kế sáng tạo (creational design pattern) đảm bảo một lớp chỉ có duy nhất một thể hiện (instance) và cung cấp một điểm truy cập toàn cục đến thể hiện đó.

#### Các Nguyên tắc Cốt lõi

1. **Thể hiện Đơn nhất (Single Instance)**: Chỉ một đối tượng của lớp tồn tại trong suốt vòng đời ứng dụng
2. **Truy cập Toàn cục (Global Access)**: Thể hiện có thể được truy cập từ bất kỳ đâu trong mã nguồn
3. **Khởi tạo Trễ (Lazy Initialization)**: Thể hiện chỉ được tạo khi cần thiết lần đầu tiên (thông thường)
4. **Tự Khởi tạo (Self-Instantiation)**: Lớp tự kiểm soát việc khởi tạo của chính nó

#### Ví dụ Tương tự Đơn giản

Hãy nghĩ về singleton như tổng thống của một quốc gia:
- Chỉ có một tổng thống tại một thời điểm (thể hiện đơn nhất)
- Mọi người đều biết ai là tổng thống (truy cập toàn cục)
- Tổng thống được bầu khi cần thiết (khởi tạo trễ)
- Hệ thống bầu cử kiểm soát ai trở thành tổng thống (tự khởi tạo)

#### Biểu diễn Trực quan

```
Lớp Thông thường:
MyClass() → Thể hiện A
MyClass() → Thể hiện B  (các thể hiện khác nhau)
MyClass() → Thể hiện C

Lớp Singleton:
MySingleton() → Thể hiện X
MySingleton() → Thể hiện X  (cùng một thể hiện)
MySingleton() → Thể hiện X  (cùng một thể hiện)
```

#### Ví dụ Mã nguồn

```python
# Lớp thông thường - tạo nhiều thể hiện
class RegularClass:
    pass

obj1 = RegularClass()
obj2 = RegularClass()
print(id(obj1) == id(obj2))  # False - các thể hiện khác nhau

# Singleton - luôn trả về cùng một thể hiện
class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

singleton1 = Singleton()
singleton2 = Singleton()
print(id(singleton1) == id(singleton2))  # True - cùng thể hiện!
```

---

### 1.2: Khi nào nên sử dụng Singleton

#### Các Trường hợp Sử dụng Phù hợp ✅

Sử dụng Singleton khi:

1. **Chính xác một thể hiện là cần thiết**
   - Ví dụ: Quản lý pool kết nối cơ sở dữ liệu
   - Lý do: Nhiều pool sẽ lãng phí tài nguyên

2. **Cần điểm truy cập toàn cục**
   - Ví dụ: Cấu hình ứng dụng
   - Lý do: Mọi thành phần cần truy cập cấu hình

3. **Tài nguyên tốn kém để tạo**
   - Ví dụ: Thể hiện Logger
   - Lý do: Tiết kiệm bộ nhớ và thời gian khởi tạo

4. **Cần phối hợp**
   - Ví dụ: Bộ lập lịch công việc
   - Lý do: Nhiều bộ lập lịch sẽ xung đột

5. **Cần kiểm soát tập trung**
   - Ví dụ: Quản lý bộ nhớ đệm
   - Lý do: Bộ nhớ đệm đơn nhất đảm bảo tính nhất quán

#### Khi KHÔNG nên Sử dụng Singleton ❌

Tránh Singleton khi:

1. **Có thể cần nhiều thể hiện sau này**
   - Yêu cầu tương lai có thể thay đổi
   - Khó tái cấu trúc từ singleton sang nhiều thể hiện

2. **Kiểm thử là quan trọng**
   - Singleton làm kiểm thử đơn vị khó khăn
   - Trạng thái toàn cục tồn tại giữa các bài kiểm tra

3. **Cần xử lý song song**
   - Thể hiện đơn nhất có thể trở thành nút thắt cổ chai
   - Có thể cần nhiều thể hiện cho các luồng khác nhau

4. **Biến cấp module đơn giản là đủ**
   - Các module Python tự nhiên là singleton
   - Không cần triển khai mẫu phức tạp

5. **Bạn chỉ đang tránh truyền tham số**
   - Tiêm phụ thuộc (Dependency Injection) thường tốt hơn
   - Phụ thuộc rõ ràng dễ hiểu hơn

---

## Chương 2: Lợi ích, Hạn chế và Trường hợp Sử dụng

### 2.1: Lợi ích và Hạn chế

#### Lợi ích ✅

1. **Kiểm soát Truy cập**
   - Điểm kiểm soát đơn nhất cho thể hiện
   - Có thể thêm ghi log truy cập, xác thực, v.v.

2. **Giảm Dung lượng Bộ nhớ**
   - Chỉ một thể hiện tồn tại
   - Tài nguyên được chia sẻ thay vì trùng lặp

3. **Khởi tạo Trễ**
   - Thể hiện chỉ được tạo khi cần
   - Khởi động ứng dụng nhanh hơn

4. **Truy cập Toàn cục**
   - Có thể truy cập từ bất kỳ đâu
   - Không cần truyền thể hiện xung quanh

5. **Tính Nhất quán Trạng thái**
   - Tất cả mã đều thấy cùng trạng thái
   - Không có vấn đề đồng bộ giữa các thể hiện

#### Hạn chế ❌

1. **Trạng thái Toàn cục**
   - Làm mã khó hiểu hơn
   - Phụ thuộc ẩn
   - "Tác động kỳ lạ từ xa"

2. **Khó khăn trong Kiểm thử**
   - Khó mock hoặc stub
   - Trạng thái tồn tại giữa các bài kiểm tra
   - Các bài kiểm tra có thể ảnh hưởng lẫn nhau

3. **Khớp nối Chặt chẽ**
   - Mã trở nên phụ thuộc vào singleton
   - Khó thay đổi hoặc thay thế

4. **Vi phạm Nguyên tắc Trách nhiệm Đơn nhất**
   - Lớp quản lý CẢ chức năng CỦA NÓ VÀ việc khởi tạo của nó
   - Hai lý do để thay đổi

5. **Vấn đề Đồng thời**
   - An toàn luồng đòi hỏi triển khai cẩn thận
   - Có thể trở thành nút thắt cổ chai về hiệu suất

6. **Phụ thuộc Ẩn**
   - Phụ thuộc không hiển thị trong chữ ký hàm
   - Khó hiểu và bảo trì hơn

---

### 2.2: Các trường hợp sử dụng phổ biến

#### 1. Quản lý Cấu hình

```python
class Config(metaclass=MetaclassSingleton):
    def __init__(self):
        self.settings = {}

    def load(self, file_path):
        # Tải cấu hình một lần
        pass

    def get(self, key, default=None):
        return self.settings.get(key, default)

# Sử dụng trong toàn bộ ứng dụng
config = Config()
max_connections = config.get('max_connections', 100)
```

**Tại sao Singleton?** Cấu hình được tải một lần, chia sẻ mọi nơi.

#### 2. Pool Kết nối Cơ sở dữ liệu

```python
class DatabaseManager(metaclass=MetaclassSingleton):
    def __init__(self):
        self.connection_pool = create_pool()

    def execute_query(self, query):
        connection = self.connection_pool.get_connection()
        return connection.execute(query)

# Pool đơn nhất cho toàn bộ ứng dụng
db = DatabaseManager()
```

**Tại sao Singleton?** Tốn kém để tạo, nên được chia sẻ.

#### 3. Ghi Log

```python
class Logger(metaclass=MetaclassSingleton):
    def __init__(self):
        self.file = open('app.log', 'a')

    def log(self, message):
        self.file.write(f"{datetime.now()}: {message}\n")

# Tệp log đơn nhất cho tất cả các thành phần
logger = Logger()
logger.log("Ứng dụng đã khởi động")
```

**Tại sao Singleton?** Ghi log tập trung, xử lý tệp đơn nhất.

#### 4. Bộ nhớ Đệm

```python
class Cache(metaclass=MetaclassSingleton):
    def __init__(self):
        self._cache = {}

    def get(self, key):
        return self._cache.get(key)

    def set(self, key, value):
        self._cache[key] = value

# Bộ nhớ đệm chia sẻ trong toàn bộ ứng dụng
cache = Cache()
```

**Tại sao Singleton?** Bộ nhớ đệm chia sẻ đảm bảo tính nhất quán.

---

### 2.3: Các Phản-mẫu và Cạm bẫy

#### 1. Sử dụng Singleton để Tránh Truyền Tham số

**❌ Phản-mẫu:**
```python
class DataProcessor:
    def process(self):
        config = Config.get_instance()  # Phụ thuộc ẩn
        return config.get('processing_mode')
```

**✅ Tốt hơn:**
```python
class DataProcessor:
    def __init__(self, config):  # Phụ thuộc rõ ràng
        self.config = config

    def process(self):
        return self.config.get('processing_mode')
```

#### 2. Singleton với Trạng thái Có thể Thay đổi

**❌ Có vấn đề:**
```python
class Counter(metaclass=MetaclassSingleton):
    def __init__(self):
        self.count = 0  # Trạng thái có thể thay đổi!

    def increment(self):
        self.count += 1
```

**Vấn đề:** Trạng thái toàn cục có thể thay đổi dẫn đến hành vi không thể dự đoán, đặc biệt trong các tình huống đồng thời.

#### 3. Không An toàn Luồng

**❌ Nguy hiểm:**
```python
class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:  # Điều kiện tranh chấp (Race condition)!
            cls._instance = super().__new__(cls)
        return cls._instance
```

**Vấn đề:** Nhiều luồng có thể tạo nhiều thể hiện.

#### 4. Kế thừa Singleton

**❌ Phức tạp:**
```python
class Base(metaclass=MetaclassSingleton):
    pass

class Derived(Base):
    pass
```

**Vấn đề:** Kế thừa và singleton không kết hợp tốt. Cái nào là singleton?

---

### 2.4: Các Lựa chọn Thay thế

#### 1. Tiêm Phụ thuộc (Dependency Injection)

**Thay vì:**
```python
class Service:
    def process(self):
        db = DatabaseManager.get_instance()
```

**Sử dụng:**
```python
class Service:
    def __init__(self, db):
        self.db = db

    def process(self):
        # Sử dụng self.db
```

**Lợi ích:** Có thể kiểm thử, linh hoạt, phụ thuộc rõ ràng.

#### 2. Biến Cấp Module (Python)

**Thay vì:**
```python
class Config(metaclass=MetaclassSingleton):
    pass

config = Config.get_instance()
```

**Sử dụng:**
```python
# config.py
SETTINGS = {
    'key': 'value'
}

# other.py
from config import SETTINGS
```

**Lợi ích:** Đơn giản hơn, Pythonic hơn, tự nhiên là singleton.

#### 3. Mẫu Monostate

**Thay vì:** Singleton (một thể hiện)

**Sử dụng:** Monostate (trạng thái chia sẻ, nhiều thể hiện)

```python
class Monostate:
    _shared_state = {}

    def __init__(self):
        self.__dict__ = self._shared_state
```

**Lợi ích:** Trông như lớp thông thường, chia sẻ trạng thái.

#### 4. Mẫu Factory

**Thay vì:** Singleton tự kiểm soát việc tạo của nó

**Sử dụng:** Factory trả về thể hiện được lưu trong bộ nhớ đệm

```python
class Factory:
    _cache = {}

    def get_instance(self, key):
        if key not in self._cache:
            self._cache[key] = create_object(key)
        return self._cache[key]
```

**Lợi ích:** Linh hoạt hơn, dễ kiểm thử hơn.

---

## Tóm tắt Phần I

### Những Điểm Chính

1. **Singleton đảm bảo chỉ một thể hiện tồn tại**
2. **Sử dụng cho các tài nguyên tốn kém nên được chia sẻ**
3. **Lưu ý khó khăn trong kiểm thử**
4. **Xem xét các lựa chọn thay thế như tiêm phụ thuộc**
5. **Trong Python, các module là singleton tự nhiên**

### Danh sách Kiểm tra Quyết định

Trước khi triển khai Singleton, hãy tự hỏi:

- [ ] Tôi có thực sự cần chỉ MỘT thể hiện không?
- [ ] Truy cập toàn cục có thực sự cần thiết không?
- [ ] Điều này sẽ làm kiểm thử khó hơn không?
- [ ] Tôi có thể sử dụng tiêm phụ thuộc thay thế không?
- [ ] Một biến cấp module có đủ không?
- [ ] Tôi chỉ đang tránh truyền tham số không?

Nếu bạn trả lời "có" cho bất kỳ câu hỏi nào trong ba câu cuối, **hãy xem xét lại việc sử dụng Singleton**.

---

# PHẦN II: TRIỂN KHAI VÀ THỰC HÀNH

## Chương 3: Các Phương pháp Triển khai

### Tổng quan

Chương này cung cấp hướng dẫn từng bước về tất cả các cách triển khai singleton trong dự án này.

---

### 3.1: Singleton Cơ bản

**Tệp**: `Source/singletons/basic_singleton.py`

**Phương pháp**: Ghi đè phương thức `__new__`

**An toàn Luồng**: ❌ KHÔNG

**Mã Chính**:
```python
class BasicSingleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            # Khởi tạo thuộc tính ở đây
        return cls._instance
```

**Cách Hoạt động**:
1. `__new__` được gọi trước `__init__` để tạo thể hiện
2. Kiểm tra nếu `_instance` đã tồn tại
3. Nếu chưa, tạo thể hiện mới bằng `super().__new__()`
4. Lưu trữ và trả về thể hiện

**Khi nào Sử dụng**: Ứng dụng đơn luồng, mục đích giáo dục

---

### 3.2: Singleton An toàn Luồng

**Tệp**: `Source/singletons/thread_safe_singleton.py`

**Phương pháp**: Mẫu khóa kiểm tra kép (Double-checked locking)

**An toàn Luồng**: ✅ CÓ

**Mã Chính**:
```python
class ThreadSafeSingleton:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:  # Kiểm tra đầu tiên (không có khóa)
            with cls._lock:  # Lấy khóa
                if cls._instance is None:  # Kiểm tra thứ hai (có khóa)
                    cls._instance = super().__new__(cls)
        return cls._instance
```

**Cách Hoạt động**:
1. Kiểm tra đầu tiên: Đường đi nhanh khi thể hiện tồn tại (không có chi phí khóa)
2. Lấy khóa: Chỉ khi thể hiện không tồn tại
3. Kiểm tra thứ hai: Ngăn điều kiện tranh chấp (luồng khác có thể đã tạo thể hiện)
4. Tạo thể hiện an toàn

**Khi nào Sử dụng**: Ứng dụng sản xuất, môi trường đa luồng

---

### 3.3: Singleton dùng Metaclass

**Tệp**: `Source/singletons/metaclass_singleton.py`

**Phương pháp**: Metaclass tùy chỉnh

**An toàn Luồng**: ✅ CÓ

**Mã Chính**:
```python
class MetaclassSingleton(type):
    _instances = {}
    _lock = threading.Lock()

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            with cls._lock:
                if cls not in cls._instances:
                    instance = super().__call__(*args, **kwargs)
                    cls._instances[cls] = instance
        return cls._instances[cls]

# Sử dụng
class MyClass(metaclass=MetaclassSingleton):
    pass
```

**Cách Hoạt động**:
1. Metaclass kiểm soát việc khởi tạo lớp
2. `__call__` được gọi khi bạn gọi `MyClass()`
3. Lưu trữ các thể hiện trong từ điển (một cho mỗi lớp)
4. An toàn luồng với khóa kiểm tra kép

**Khi nào Sử dụng**: Nhiều lớp singleton, dự án Python nâng cao

---

### 3.4: Singleton Cấp Module

**Tệp**: `Source/utils/logger.py`

**Phương pháp**: Biến cấp module

**An toàn Luồng**: ✅ CÓ (Tải module Python là an toàn luồng)

**Mã Chính**:
```python
# logger.py
class ModuleLogger:
    # ... triển khai ...

# Tạo thể hiện đơn nhất ở cấp module
logger = ModuleLogger("SingletonDemo")

# Sử dụng trong các tệp khác
from Source.utils.logger import logger
logger.info("Thông điệp")
```

**Cách Hoạt động**:
1. Python lưu các module đã nhập vào bộ nhớ đệm
2. Mã module chạy một lần khi nhập đầu tiên
3. Các lần nhập tiếp theo lấy module đã lưu
4. Thể hiện được tạo một lần ở cấp module

**Khi nào Sử dụng**: Tiện ích đơn giản, phương pháp Pythonic nhất

---

### 3.5: Kiểm thử Singleton

#### Đặt lại Giữa các Bài kiểm tra

```python
def test_singleton():
    # Đặt lại trước khi kiểm tra
    MySingleton.reset_instance()

    # Logic kiểm tra
    instance = MySingleton.get_instance()
    assert instance is not None

    # Dọn dẹp
    MySingleton.reset_instance()
```

#### Kiểm thử An toàn Luồng

```python
def test_thread_safety():
    import threading

    instances = []

    def worker():
        instance = MySingleton.get_instance()
        instances.append(id(instance))

    threads = [threading.Thread(target=worker) for _ in range(100)]
    [t.start() for t in threads]
    [t.join() for t in threads]

    # Tất cả phải là cùng một thể hiện
    assert len(set(instances)) == 1
```

---

## Chương 4: Hướng dẫn Sử dụng và Thực hành Tốt nhất

### 4.1: Chạy các Demo

#### Tất cả các Demo
```bash
python Executable/run_all_demos.py
```

#### Demo Riêng lẻ
```bash
python Executable/run_basic_demo.py
python Executable/run_threading_demo.py
python Executable/run_database_demo.py
```

---

### 4.2: Lựa chọn Phương pháp Triển khai Phù hợp

| Trường hợp Sử dụng | Triển khai | Lý do |
|----------|---------------|---------|
| Ứng dụng đơn luồng | BasicSingleton | Đơn giản nhất, nhanh nhất |
| Ứng dụng đa luồng | ThreadSafeSingleton | An toàn luồng |
| Nhiều lớp singleton | MetaclassSingleton | Mẫu có thể tái sử dụng |
| Tiện ích đơn giản | Biến cấp module | Pythonic nhất |

---

### 4.3: Các Thực hành Tốt nhất

#### NÊN ✅

1. **Sử dụng cho tài nguyên tốn kém**
   ```python
   class DatabasePool(metaclass=MetaclassSingleton):
       def __init__(self):
           self.pool = create_expensive_pool()
   ```

2. **Làm cho an toàn luồng trong sản xuất**
   ```python
   # Sử dụng ThreadSafeSingleton hoặc MetaclassSingleton
   ```

3. **Cung cấp reset cho kiểm thử**
   ```python
   @classmethod
   def reset_instance(cls):
       cls._instance = None
   ```

#### KHÔNG NÊN ❌

1. **Đừng chỉ sử dụng để tránh tham số**
   ```python
   # Tệ
   def process():
       config = Config.get_instance()

   # Tốt
   def process(config):
       # Sử dụng config
   ```

2. **Đừng quên an toàn luồng**
   ```python
   # Tệ - điều kiện tranh chấp
   if cls._instance is None:
       cls._instance = create()

   # Tốt - an toàn luồng
   with cls._lock:
       if cls._instance is None:
           cls._instance = create()
   ```

---

### 4.4: Các Cạm bẫy Phổ biến

#### 1. Khó khăn trong Kiểm thử

**Vấn đề**: Trạng thái Singleton tồn tại giữa các bài kiểm tra

**Giải pháp**: Đặt lại trong setUp/tearDown
```python
def setUp(self):
    MySingleton.reset_instance()
```

#### 2. Phụ thuộc Ẩn

**Vấn đề**: Khó thấy một hàm phụ thuộc vào cái gì

**Giải pháp**: Sử dụng tiêm phụ thuộc
```python
def process(config):  # Phụ thuộc rõ ràng
    # ...
```

#### 3. An toàn Luồng

**Vấn đề**: Nhiều thể hiện được tạo trong truy cập đồng thời

**Giải pháp**: Sử dụng khóa và khóa kiểm tra kép

---

### 4.5: Bài tập Thực hành

#### Bài tập 1: Triển khai Cache Singleton

Tạo một cache singleton an toàn luồng lưu trữ các cặp khóa-giá trị.

#### Bài tập 2: Kiểm thử An toàn Luồng

Viết một bài kiểm tra sinh ra 100 luồng và xác minh chỉ một thể hiện tồn tại.

#### Bài tập 3: Chuyển đổi sang Tiêm Phụ thuộc

Lấy một lớp sử dụng singleton và tái cấu trúc để sử dụng tiêm phụ thuộc.

---

# PHẦN III: TÀI LIỆU THAM KHẢO VÀ HƯỚNG DẪN

## Chương 5: Điều hướng Tài liệu và Lộ trình Học tập

### 5.1: Tổng quan Tài liệu

Chào mừng đến với tài liệu toàn diện về Dự án Demo Mẫu Singleton. Tài liệu này sẽ giúp bạn hiểu mẫu thiết kế Singleton thông qua lý thuyết, ví dụ và các triển khai thực tế.

Tài liệu được tổ chức để hỗ trợ học tập tiến bộ:

1. **Phần I**: Lý thuyết và khái niệm về mẫu
2. **Phần II**: Chi tiết triển khai từng bước
3. **Phần III**: Cách sử dụng và khi nào áp dụng mẫu
4. **Phụ lục**: Tài nguyên bổ sung và đọc thêm

---

### 5.2: Điều hướng Nhanh theo Trình độ

#### Dành cho Người mới Bắt đầu Hoàn toàn

**Bắt đầu ở đây nếu bạn chưa bao giờ nghe về mẫu Singleton:**

1. Đọc Phần I - Chương 1 và 2
   - Hiểu Singleton là gì
   - Học khi nào sử dụng nó
   - Nhận biết các trường hợp sử dụng phổ biến

2. Chạy demo cơ bản:
   ```bash
   python Executable/run_basic_demo.py
   ```

3. Đọc Phần II - Phần Singleton Cơ bản
   - Xem cách nó được triển khai
   - Hiểu mã từng dòng

4. Thử sửa đổi `Source/singletons/basic_singleton.py`
   - Thêm phương thức của riêng bạn
   - Kiểm tra các kịch bản khác nhau

**Thời gian Cần thiết**: ~20-30 phút

#### Dành cho Nhà phát triển Trung cấp

**Bắt đầu ở đây nếu bạn hiểu mẫu nhưng muốn xem các triển khai Python:**

1. Xem lại các triển khai trong `Source/singletons/`:
   - `basic_singleton.py` - Phương pháp cổ điển
   - `thread_safe_singleton.py` - Sẵn sàng cho sản xuất
   - `metaclass_singleton.py` - Python nâng cao

2. Chạy tất cả các demo:
   ```bash
   python Executable/run_all_demos.py
   ```

3. Đọc Chương 4
   - Các thực hành tốt nhất
   - Khi KHÔNG sử dụng singleton
   - Các lựa chọn thay thế

4. Nghiên cứu các tệp kiểm thử trong `tests/`
   - Xem cách kiểm thử singleton
   - Hiểu kiểm thử an toàn luồng

**Thời gian Cần thiết**: ~30-45 phút

#### Dành cho Nhà phát triển Nâng cao

**Bắt đầu ở đây nếu bạn muốn chi tiết triển khai sâu và các thực hành tốt nhất:**

1. Đọc Chương 3 hoàn toàn
   - Các mẫu an toàn luồng
   - Triển khai metaclass
   - Các cân nhắc về hiệu suất

2. Nghiên cứu các ứng dụng thực tế:
   - `Source/singletons/database_manager.py`
   - `Source/singletons/config_manager.py`

3. Xem lại Chương 4 - Phần Phản-mẫu
   - Các cạm bẫy phổ biến
   - Khi nào tránh singleton
   - Các mẫu thay thế

4. Kiểm tra kiểm thử an toàn luồng:
   ```bash
   pytest tests/test_thread_safety.py -v
   ```

**Thời gian Cần thiết**: ~45-60 phút

---

### 5.3: Mục tiêu Học tập

Sau khi hoàn thành tài liệu và ví dụ này, bạn sẽ có thể:

#### Mục tiêu Kiến thức ✓

- **Giải thích** mẫu Singleton là gì bằng lời của riêng bạn
- **Xác định** các kịch bản mà Singleton phù hợp
- **Nhận biết** khi KHÔNG sử dụng mẫu Singleton
- **Mô tả** sự cân bằng giữa các phương pháp triển khai khác nhau
- **Hiểu** các mối quan tâm về an toàn luồng trong các triển khai singleton

#### Mục tiêu Kỹ năng ✓

- **Triển khai** một singleton cơ bản trong Python
- **Triển khai** một singleton an toàn luồng sử dụng khóa
- **Triển khai** một singleton dựa trên metaclass
- **Kiểm thử** các triển khai singleton hiệu quả
- **Áp dụng** mẫu singleton vào các vấn đề thực tế

#### Mục tiêu Ứng dụng ✓

- **Chọn** triển khai singleton phù hợp cho trường hợp sử dụng của bạn
- **Tái cấu trúc** mã hiện có để sử dụng singleton khi thích hợp
- **Đánh giá** khi các lựa chọn thay thế singleton tốt hơn
- **Gỡ lỗi** các vấn đề liên quan đến singleton phổ biến

---

### 5.4: Tham khảo Cấu trúc Dự án

```
Tài liệu/
├── README.md                   # Điều hướng và tổng quan
├── singleton_pattern.md        # Lý thuyết mẫu (LÀ GÌ và TẠI SAO)
├── implementation_guide.md     # Chi tiết triển khai (NHƯ THẾ NÀO)
├── usage_guide.md              # Hướng dẫn sử dụng (KHI NÀO và Ở ĐÂU)
├── references.md               # Tài nguyên bổ sung
└── diagrams/
    ├── singleton_uml.png       # Sơ đồ lớp UML
    ├── sequence_diagram.png    # Trình tự tạo thể hiện
    └── structure_diagram.png   # Cấu trúc dự án

Mã nguồn/
├── Source/singletons/          # Triển khai mẫu
├── Executable/                 # Demo có thể chạy
├── tests/                      # Ví dụ kiểm thử
└── Database/                   # Ví dụ tích hợp cơ sở dữ liệu
```

---

### 5.5: Cách Sử dụng Tài liệu này

#### Đọc Trực tuyến

Tất cả tài liệu ở định dạng Markdown và có thể đọc trực tiếp:

```bash
# Trên Linux/Mac
cat Doc/singleton_pattern.md

# Sử dụng trình xem Markdown
markdownlive Doc/singleton_pattern.md

# Hoặc mở trong trình soạn thảo/IDE yêu thích của bạn
```

#### In/PDF

Để tạo PDF:

```bash
# Sử dụng pandoc (nếu đã cài đặt)
pandoc Doc/singleton_pattern.md -o singleton_pattern.pdf

# Hoặc sử dụng tính năng xuất của trình soạn thảo Markdown của bạn
```

#### Theo dõi

**Phương pháp được khuyến nghị**:

1. Mở tài liệu trong một cửa sổ
2. Mở `Source/singletons/` trong trình soạn thảo mã trong cửa sổ khác
3. Có một terminal sẵn sàng để chạy demo
4. Giữ một tệp Python thử nghiệm cho các thí nghiệm

Ví dụ bố trí không gian làm việc:
```
+----------------+----------------+
|                |                |
|  Tài liệu      |  Mã nguồn      |
|                |                |
+----------------+----------------+
|         Terminal               |
+--------------------------------+
```

---

## Chương 6: Tài liệu Tham khảo và Nguồn học thêm

### 6.1: Tài liệu Chính thức

#### Python
- [Python Data Model](https://docs.python.org/3/reference/datamodel.html) - `__new__` và `__init__`
- [Python Threading](https://docs.python.org/3/library/threading.html) - An toàn luồng
- [Python Metaclasses](https://docs.python.org/3/reference/datamodel.html#metaclasses) - OOP nâng cao
- [PEP 8](https://pep8.org/) - Hướng dẫn Phong cách Python

---

### 6.2: Sách về Mẫu Thiết kế

- **"Design Patterns: Elements of Reusable Object-Oriented Software"** (Gang of Four)
  - Cuốn sách mẫu thiết kế gốc
  - Chương về mẫu Singleton

- **"Head First Design Patterns"**
  - Giới thiệu thân thiện với người mới bắt đầu
  - Phương pháp học tập trực quan

- **"Python Design Patterns"** của Brandon Rhodes
  - Các triển khai cụ thể cho Python
  - Các lựa chọn thay thế Pythonic

---

### 6.3: Tài nguyên Trực tuyến

- [Refactoring Guru - Singleton](https://refactoring.guru/design-patterns/singleton)
  - Giải thích rõ ràng với sơ đồ
  - Triển khai nhiều ngôn ngữ

- [SourceMaking - Singleton](https://sourcemaking.com/design_patterns/singleton)
  - Cấu trúc mẫu và ví dụ

- [Real Python - Singleton Pattern](https://realpython.com/factory-method-python/)
  - Hướng dẫn cụ thể cho Python

---

### 6.4: An toàn Luồng

- [Python GIL](https://docs.python.org/3/glossary.html#term-global-interpreter-lock)
  - Hiểu mô hình threading của Python

- [Threading Best Practices](https://docs.python.org/3/library/threading.html#using-locks-conditions-and-semaphores)
  - Khóa, điều kiện, semaphore

---

### 6.5: Các Mẫu Thay thế

- **Dependency Injection**: [Python Dependency Injector](https://python-dependency-injector.ets-labs.org/)
- **Factory Pattern**: [Factory Method Pattern](https://refactoring.guru/design-patterns/factory-method)
- **Monostate Pattern**: [Monostate vs Singleton](https://stackoverflow.com/questions/1300939/monostate-vs-singleton)

---

### 6.6: Tài nguyên Kiểm thử

- [pytest Documentation](https://docs.pytest.org/)
  - Framework kiểm thử được sử dụng trong dự án này

- [pytest-xdist](https://pytest-xdist.readthedocs.io/)
  - Thực thi kiểm thử song song

---

# PHỤ LỤC A: SƠ ĐỒ VÀ MINH HỌA

## Hình A.1: Sơ đồ lớp UML của Singleton

```mermaid
classDiagram
    class BasicSingleton {
        <<Singleton>>
        -_instance : BasicSingleton
        -created_at : datetime
        -access_count : int
        +__new__(cls) BasicSingleton
        +get_instance() BasicSingleton
        +reset_instance() None
        +get_instance_info() dict
    }
```

**Mô tả**:
Sơ đồ lớp UML này thể hiện cấu trúc của lớp BasicSingleton. Các điểm chính:
- `_instance` là biến lớp (được chia sẻ giữa tất cả các "thể hiện")
- `__new__` kiểm soát việc tạo đối tượng
- `get_instance()` cung cấp truy cập rõ ràng
- Chỉ MỘT thể hiện tồn tại tại thời điểm chạy

---

## Hình A.2: Sơ đồ tuần tự của Singleton an toàn luồng

```mermaid
sequenceDiagram
    participant T1 as Luồng 1
    participant T2 as Luồng 2
    participant S as Lớp Singleton

    T1->>S: get_instance()
    Note over S: Kiểm tra: _instance == None? (Kiểm tra đầu - không khóa)
    Note over T1,S: Có, lấy khóa

    T2->>S: get_instance()
    Note over T2,S: Đợi khóa...

    Note over S: Kiểm tra: _instance == None? (Kiểm tra thứ hai - có khóa)
    Note over S: Có, tạo thể hiện
    S->>T1: Trả về thể hiện
    Note over S: Giải phóng khóa

    Note over S: Lấy khóa
    Note over S: Kiểm tra: _instance == None? (Kiểm tra thứ hai)
    Note over S: Không! Thể hiện đã tồn tại
    Note over S: Giải phóng khóa
    S->>T2: Trả về thể hiện hiện có

    Note over T1,T2: Kết quả: Cả hai luồng đều nhận được CÙNG thể hiện!
```

**Mô tả**:
Sơ đồ tuần tự này minh họa mẫu khóa kiểm tra kép (double-checked locking) trong Singleton an toàn luồng:
- Kiểm tra đầu tiên: Đường đi nhanh khi thể hiện tồn tại (không có chi phí khóa)
- Lấy khóa: Chỉ khi thể hiện không tồn tại
- Kiểm tra thứ hai: Ngăn điều kiện tranh chấp - luồng khác có thể đã tạo thể hiện
- Cả hai luồng cuối cùng nhận được cùng một thể hiện, đảm bảo tính duy nhất

---

## Hình A.3: Sơ đồ cấu trúc dự án

```mermaid
graph TD
    A[bao_cao_mau_thiet_ke] --> B[Source/]
    A --> C[Executable/]
    A --> D[Database/]
    A --> E[Doc/]
    A --> F[tests/]

    B --> B1[singletons/]
    B --> B2[demos/]
    B --> B3[utils/]

    B1 --> B1a[basic_singleton.py<br/>Phương pháp cổ điển]
    B1 --> B1b[thread_safe_singleton.py<br/>Sẵn sàng sản xuất]
    B1 --> B1c[metaclass_singleton.py<br/>Mẫu nâng cao]
    B1 --> B1d[database_manager.py<br/>Ví dụ thực tế]
    B1 --> B1e[config_manager.py<br/>Ví dụ thực tế]

    B2 --> B2a[demo_basic.py<br/>Hành vi cơ bản]
    B2 --> B2b[demo_threading.py<br/>An toàn luồng]
    B2 --> B2c[demo_database.py<br/>Sử dụng thực tế]

    B3 --> B3a[logger.py<br/>Singleton cấp module]

    C --> C1[run_all_demos.py<br/>★ Chạy tất cả]
    C --> C2[run_basic_demo.py]
    C --> C3[run_threading_demo.py]
    C --> C4[run_database_demo.py]

    D --> D1[init_database.sql]
    D --> D2[sample_data.sql]
    D --> D3[singleton_demo.db]

    E --> E1[README.md<br/>★ Bắt đầu đây]
    E --> E2[singleton_pattern.md<br/>Lý thuyết]
    E --> E3[implementation_guide.md<br/>Cách triển khai]
    E --> E4[usage_guide.md<br/>Thực hành tốt nhất]
    E --> E5[references.md<br/>Tài nguyên thêm]

    F --> F1[test_basic_singleton.py]
    F --> F2[test_thread_safety.py]
    F --> F3[test_database_manager.py]

    style A fill:#e1f5ff
    style C1 fill:#fff4e1
    style E1 fill:#fff4e1
```

**Mô tả**:
Sơ đồ cấu trúc dự án thể hiện tổ chức của dự án demo Singleton:

**Lộ trình Học tập được Khuyến nghị**:
1. Đọc `Doc/README.md` - Bắt đầu ở đây
2. Chạy `Executable/run_all_demos.py` - Xem mẫu hoạt động
3. Nghiên cứu mã trong `Source/singletons/` - Hiểu triển khai
4. Đọc `Doc/singleton_pattern.md` - Học lý thuyết
5. Thực hành với các bài tập trong tài liệu

**Các Thư mục Chính**:
- **Source/**: Triển khai cốt lõi của các mẫu singleton
- **Executable/**: Các script có thể chạy để demo ★ BẮT ĐẦU Ở ĐÂY
- **Database/**: Ví dụ tích hợp cơ sở dữ liệu
- **Doc/**: Tài liệu toàn diện ★ ĐỌC CÁI NÀY
- **tests/**: Ví dụ kiểm thử

---

# KẾT LUẬN

## Tóm tắt Những Điểm Chính

Mẫu thiết kế Singleton là một công cụ mạnh mẽ trong lập trình hướng đối tượng, nhưng phải được sử dụng một cách thận trọng và đúng lúc.

### Khi Nào Nên Sử dụng Singleton

✅ Sử dụng Singleton khi:
- Bạn thực sự cần chính xác MỘT thể hiện của một lớp
- Tài nguyên tốn kém để tạo và nên được chia sẻ
- Cần điểm truy cập toàn cục được kiểm soát
- Ví dụ: Pool kết nối cơ sở dữ liệu, quản lý cấu hình, logger

### Khi Nào Tránh Singleton

❌ Tránh Singleton khi:
- Chỉ đang cố tránh truyền tham số
- Kiểm thử là quan trọng và Singleton làm phức tạp việc kiểm thử
- Có thể cần nhiều thể hiện trong tương lai
- Một biến cấp module Python đơn giản là đủ

### Các Triển khai trong Python

1. **Basic Singleton**: Đơn giản nhất, phù hợp cho ứng dụng đơn luồng
2. **Thread-Safe Singleton**: Sử dụng khóa kiểm tra kép, an toàn cho môi trường đa luồng
3. **Metaclass Singleton**: Phương pháp Pythonic nâng cao, có thể tái sử dụng
4. **Module-Level**: Pythonic nhất, sử dụng tính năng module singleton tự nhiên của Python

### Lời Khuyên Cuối cùng

- **Ưu tiên đơn giản**: Trong Python, biến cấp module thường là lựa chọn tốt nhất
- **Cân nhắc các lựa chọn thay thế**: Tiêm phụ thuộc thường tốt hơn Singleton
- **Luôn đảm bảo an toàn luồng**: Trong môi trường sản xuất, sử dụng triển khai an toàn luồng
- **Cung cấp khả năng kiểm thử**: Bao gồm phương thức `reset_instance()` cho kiểm thử
- **Tài liệu hóa quyết định**: Giải thích tại sao Singleton cần thiết trong trường hợp cụ thể của bạn

### Nguồn Học Thêm

Để tiếp tục học tập về mẫu thiết kế và các thực hành tốt nhất trong Python:
- Xem Chương 6 cho tài liệu tham khảo chi tiết
- Thực hành với các bài tập trong Chương 4
- Nghiên cứu mã nguồn trong thư mục `Source/`
- Chạy và thử nghiệm với các demo trong `Executable/`

---

## BẢN QUYỀN VÀ GIẤY PHÉP

Tài liệu này được tạo ra cho mục đích giáo dục. Mã nguồn và tài liệu có thể được sử dụng tự do cho mục đích học tập và nghiên cứu.

**Phiên bản Tài liệu**: 1.0
**Ngày Cập nhật Cuối**: 2025-10-25
**Ngôn ngữ**: Tiếng Việt (Vietnamese)
**Dịch từ**: Tài liệu tiếng Anh gốc trong thư mục `Doc/`

---

# PHỤ LỤC B: BẢN THUẬT NGỮ (GLOSSARY)

## Thuật ngữ Tiếng Việt - Tiếng Anh

Bảng thuật ngữ này cung cấp các thuật ngữ kỹ thuật chính được sử dụng trong tài liệu này với cả tiếng Việt và tiếng Anh để hỗ trợ việc học tập và tham khảo tài liệu quốc tế.

### A

| Tiếng Việt | Tiếng Anh | Giải thích |
|------------|-----------|-----------|
| An toàn luồng | Thread-safe | Khả năng hoạt động đúng trong môi trường đa luồng |
| Anti-pattern | Anti-pattern | Phản-mẫu, giải pháp tưởng chừng tốt nhưng thực ra gây vấn đề |

### C

| Tiếng Việt | Tiếng Anh | Giải thích |
|------------|-----------|-----------|
| Cache | Cache | Bộ nhớ đệm, lưu trữ tạm thời để truy cập nhanh |
| Cấu hình | Configuration | Thiết lập các tham số hoạt động của ứng dụng |

### D

| Tiếng Việt | Tiếng Anh | Giải thích |
|------------|-----------|-----------|
| Dependency Injection | Dependency Injection | Tiêm phụ thuộc, kỹ thuật cung cấp phụ thuộc từ bên ngoài |
| Design Pattern | Design Pattern | Mẫu thiết kế, giải pháp tái sử dụng cho vấn đề thiết kế phổ biến |
| Double-checked Locking | Double-checked Locking | Khóa kiểm tra kép, kỹ thuật tối ưu hóa đồng bộ |

### F

| Tiếng Việt | Tiếng Anh | Giải thích |
|------------|-----------|-----------|
| Factory Pattern | Factory Pattern | Mẫu Nhà máy, mẫu thiết kế cho việc tạo đối tượng |

### G

| Tiếng Việt | Tiếng Anh | Giải thích |
|------------|-----------|-----------|
| Global Access | Global Access | Truy cập toàn cục, có thể truy cập từ mọi nơi |

### I

| Tiếng Việt | Tiếng Anh | Giải thích |
|------------|-----------|-----------|
| Instance | Instance | Thể hiện, đối tượng cụ thể của một lớp |

### K

| Tiếng Việt | Tiếng Anh | Giải thích |
|------------|-----------|-----------|
| Khóa | Lock | Cơ chế đồng bộ ngăn truy cập đồng thời |
| Khởi tạo trễ | Lazy Initialization | Tạo đối tượng chỉ khi thực sự cần thiết |

### L

| Tiếng Việt | Tiếng Anh | Giải thích |
|------------|-----------|-----------|
| Logger | Logger | Công cụ ghi log, lưu lại các sự kiện của ứng dụng |
| Lớp | Class | Khuôn mẫu để tạo đối tượng trong OOP |
| Lớp siêu dữ liệu | Metaclass | Lớp của lớp, kiểm soát cách tạo lớp |

### M

| Tiếng Việt | Tiếng Anh | Giải thích |
|------------|-----------|-----------|
| Mẫu thiết kế | Design Pattern | Giải pháp tái sử dụng cho vấn đề thiết kế phổ biến |
| Mẫu Đơn thể | Singleton | Mẫu thiết kế đảm bảo chỉ một thể hiện tồn tại |
| Monostate Pattern | Monostate Pattern | Mẫu trạng thái đơn, chia sẻ trạng thái giữa các thể hiện |
| Module | Module | Tệp Python chứa mã có thể import |

### P

| Tiếng Việt | Tiếng Anh | Giải thích |
|------------|-----------|-----------|
| Phản-mẫu | Anti-pattern | Giải pháp tưởng chừng tốt nhưng thực ra gây vấn đề |

### R

| Tiếng Việt | Tiếng Anh | Giải thích |
|------------|-----------|-----------|
| Race Condition | Race Condition | Điều kiện tranh chấp, lỗi khi nhiều luồng truy cập đồng thời |

### S

| Tiếng Việt | Tiếng Anh | Giải thích |
|------------|-----------|-----------|
| Single Responsibility Principle | Single Responsibility Principle | Nguyên tắc trách nhiệm đơn nhất, mỗi lớp chỉ có một lý do để thay đổi |
| Singleton | Singleton | Mẫu Đơn thể, đảm bảo chỉ một thể hiện |

### T

| Tiếng Việt | Tiếng Anh | Giải thích |
|------------|-----------|-----------|
| Tài nguyên | Resource | Thành phần hệ thống cần được quản lý (bộ nhớ, kết nối, v.v.) |
| Thể hiện | Instance | Đối tượng cụ thể của một lớp |
| Thread | Thread | Luồng, đơn vị thực thi nhỏ nhất trong chương trình |
| Tiêm phụ thuộc | Dependency Injection | Kỹ thuật cung cấp phụ thuộc từ bên ngoài |
| Trạng thái toàn cục | Global State | Dữ liệu có thể truy cập từ mọi nơi trong chương trình |

## Các Cụm từ Quan trọng

### Singleton Pattern - Mẫu Singleton (Mẫu Đơn thể)

**Định nghĩa đầy đủ**: Một mẫu thiết kế sáng tạo (creational design pattern) đảm bảo một lớp chỉ có duy nhất một thể hiện và cung cấp một điểm truy cập toàn cục đến thể hiện đó.

**Sử dụng trong câu**:
- Tiếng Việt: "Chúng ta sẽ sử dụng mẫu Singleton để quản lý kết nối cơ sở dữ liệu."
- Tiếng Anh: "We will use the Singleton pattern to manage the database connection."

### Thread-Safe - An toàn Luồng

**Định nghĩa đầy đủ**: Khả năng của một đoạn mã hoạt động chính xác khi được truy cập bởi nhiều luồng đồng thời.

**Sử dụng trong câu**:
- Tiếng Việt: "Triển khai này là an toàn luồng nhờ sử dụng khóa kiểm tra kép."
- Tiếng Anh: "This implementation is thread-safe thanks to double-checked locking."

### Lazy Initialization - Khởi tạo Trễ

**Định nghĩa đầy đủ**: Kỹ thuật trì hoãn việc tạo đối tượng hoặc tính toán giá trị cho đến khi thực sự cần thiết.

**Sử dụng trong câu**:
- Tiếng Việt: "Khởi tạo trễ giúp cải thiện thời gian khởi động ứng dụng."
- Tiếng Anh: "Lazy initialization helps improve application startup time."

### Dependency Injection - Tiêm Phụ thuộc

**Định nghĩa đầy đủ**: Kỹ thuật thiết kế trong đó một đối tượng nhận các phụ thuộc của nó từ bên ngoài thay vì tự tạo ra chúng.

**Sử dụng trong câu**:
- Tiếng Việt: "Tiêm phụ thuộc thường là lựa chọn tốt hơn so với Singleton."
- Tiếng Anh: "Dependency injection is often a better choice than Singleton."

### Global State - Trạng thái Toàn cục

**Định nghĩa đầy đủ**: Dữ liệu có thể được truy cập và thay đổi từ bất kỳ đâu trong chương trình.

**Sử dụng trong câu**:
- Tiếng Việt: "Trạng thái toàn cục có thể làm cho mã khó kiểm thử và bảo trì."
- Tiếng Anh: "Global state can make code difficult to test and maintain."

---

## Ghi chú về Thuật ngữ

### Khi nào Sử dụng Tiếng Anh

Trong lập trình Python, một số thuật ngữ nên giữ nguyên tiếng Anh:

1. **Từ khóa Python**: `class`, `def`, `import`, `return`, v.v.
2. **Tên phương thức đặc biệt**: `__new__`, `__init__`, `__call__`
3. **Tên thư viện**: `threading`, `logging`, `pytest`
4. **Thuật ngữ không có bản dịch tốt**: "thread-safe", "singleton", "metaclass"

### Quy ước Dịch trong Tài liệu này

- **Lần đầu tiên**: Tiếng Việt (Tiếng Anh)
  - Ví dụ: "Mẫu Singleton (Singleton Pattern)"

- **Lần sau**: Chỉ Tiếng Việt hoặc Tiếng Anh tùy ngữ cảnh
  - Ví dụ: "mẫu Singleton" hoặc "Singleton"

- **Trong mã**: Luôn giữ tiếng Anh
  ```python
  class Singleton:  # Giữ tiếng Anh
      pass
  ```

- **Trong chú thích mã**: Tiếng Việt
  ```python
  # Kiểm tra nếu thể hiện đã tồn tại
  if cls._instance is None:
      # Tạo thể hiện mới
      cls._instance = super().__new__(cls)
  ```

---

**HẾT**
