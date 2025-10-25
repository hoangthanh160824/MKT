# Technical Terms Reference List

**Feature**: 003-vietnamese-codebase-localization
**Date**: 2025-10-25
**Purpose**: Danh sách thuật ngữ kỹ thuật giữ nguyên tiếng Anh trong quá trình việt hóa

## Design Patterns

- Singleton Pattern
- Design Pattern
- Factory Pattern
- Observer Pattern
- Decorator Pattern
- Strategy Pattern
- Metaclass

## Programming Concepts

- class
- function
- method
- object
- instance
- attribute
- variable
- import
- package
- module
- inheritance
- polymorphism
- encapsulation
- interface
- implementation
- property
- constructor
- decorator

## Threading & Concurrency

- thread-safe
- thread
- threading
- mutex
- lock
- race condition
- synchronization
- concurrent
- parallel

## Python Specific

- Python
- __init__
- __new__
- __call__
- docstring
- type hints
- PEP 8
- Pythonic

## Tools & Technologies

- Git
- pytest
- pip
- VS Code
- PyCharm
- markdown
- YAML
- JSON
- UTF-8

## File & Code Terms

- README
- requirements.txt
- .gitignore
- setup.py
- comment
- inline comment
- source code
- repository
- commit
- branch

## Testing Terms

- unit test
- integration test
- test case
- test suite
- assertion
- mock
- fixture

## Technical Actions

- refactor
- debug
- compile
- execute
- run
- install
- deploy
- validate
- verify

## Total Terms: 70+

## Usage Guidelines

1. **Giữ nguyên tất cả thuật ngữ trên** khi việt hóa documentation và comments
2. **Có thể thêm giải thích tiếng Việt** trong ngoặc hoặc câu sau nếu cần
3. **Nhất quán trong toàn bộ codebase** - dùng cùng một thuật ngữ cho cùng khái niệm
4. **Không dịch thuật ngữ** - ví dụ: "Singleton" không dịch thành "Đơn thể" hay "Đơn tử"

## Examples

### Good ✅
```
# Singleton Pattern đảm bảo class chỉ có một instance duy nhất
class BasicSingleton:
    """Class implement Singleton Pattern sử dụng decorator."""
```

### Bad ❌
```
# Mẫu thiết kế Đơn thể đảm bảo lớp chỉ có một thực thể duy nhất
class DonTheCoban:
    """Lớp thực hiện Mẫu Đơn thể sử dụng trang trí."""
```

### Good ✅
```
# Function này là thread-safe, có thể gọi từ nhiều threads đồng thời
def get_instance():
    """Lấy hoặc tạo instance của Singleton class."""
```

### Bad ❌
```
# Hàm này an toàn luồng, có thể gọi từ nhiều luồng đồng thời
def lay_the_hien():
    """Lấy hoặc tạo thực thể của lớp Đơn thể."""
```
