# Research: Việt hóa Codebase

**Feature**: 003-vietnamese-codebase-localization
**Ngày**: 2025-10-25

## Tổng quan

Tài liệu này ghi nhận các quyết định kỹ thuật và best practices cho việc localize codebase sang tiếng Việt, bao gồm việt hóa documentation, comments, và đổi tên file.

## Quyết định 1: Xử lý Thuật ngữ Kỹ thuật

### Quyết định
Giữ nguyên thuật ngữ kỹ thuật tiếng Anh, thêm chú thích giải thích tiếng Việt khi cần thiết.

### Rationale
- **Tính nhất quán với ngành**: Thuật ngữ như "Singleton Pattern", "thread-safe", "Design Pattern" được sử dụng rộng rãi trong cộng đồng lập trình Việt Nam
- **Tránh hiểu nhầm**: Bản dịch tiếng Việt của các thuật ngữ kỹ thuật thường không chuẩn hoặc gây nhầm lẫn
- **Dễ tra cứu**: Sinh viên có thể dễ dàng tìm kiếm thêm tài liệu bằng thuật ngữ tiếng Anh
- **Chuẩn quốc tế**: Khi sinh viên làm việc với tài liệu/code quốc tế, họ đã quen với thuật ngữ

### Danh sách Thuật ngữ Giữ Nguyên
- **Design Patterns**: Singleton, Factory, Observer, Strategy, etc.
- **Threading concepts**: thread-safe, mutex, lock, race condition
- **Programming terms**: class, function, method, import, package
- **Tools**: Git, Python, pytest, pip
- **File types**: markdown, docstring, comment
- **Technical concepts**: implementation, interface, inheritance, polymorphism

### Alternatives Considered
- **Dịch toàn bộ thuật ngữ**: Rejected vì thiếu standardization (ví dụ: "Singleton" có thể dịch là "Đơn thể", "Đơn tử", "Đối tượng đơn" - không có consensus)
- **Dùng thuật ngữ Anh + dịch trong ngoặc**: Rejected vì làm văn bản dài dòng, khó đọc (ví dụ: "Singleton Pattern (Mẫu thiết kế Đơn thể)")

## Quyết định 2: Chiến lược Đổi tên File

### Quyết định
- **File documentation tự tạo**: Đổi tên theo convention tiếng Việt không dấu, UPPER_SNAKE_CASE
- **File chuẩn**: Giữ nguyên tên (README.md, requirements.txt, .gitignore)
- **File code**: Giữ nguyên tên Python convention (snake_case tiếng Anh)

### Rationale
**File documentation**:
- Tên tiếng Việt giúp sinh viên nhận diện nhanh nội dung
- Không dấu để tránh vấn đề compatibility với tools/systems không hỗ trợ Unicode
- UPPER_SNAKE_CASE để phân biệt rõ với code files (thường là lowercase_snake_case)
- Ví dụ: `USER_GUIDE.md` → `HUONG_DAN_SU_DUNG.md`

**File chuẩn**:
- README.md, requirements.txt, .gitignore là convention được công cụ (Git, pip) expect
- Đổi tên sẽ break tools và workflows
- Giải pháp: Giữ tên, việt hóa nội dung bên trong

**File code**:
- Python convention (PEP 8) khuyến nghị snake_case tiếng Anh
- Tên file Python phải match với module name trong import statements
- Đổi tên sẽ break imports và violate Python conventions
- Giải pháp: Giữ tên file, việt hóa comments/docstrings bên trong

### Mapping Rules
```
# Documentation files - Đổi tên
USER_GUIDE.md → HUONG_DAN_SU_DUNG.md
INSTALLATION.md → HUONG_DAN_CAI_DAT.md
API_REFERENCE.md → TAI_LIEU_THAM_KHAO_API.md

# Standard files - Giữ nguyên tên, việt hóa nội dung
README.md → README.md (nội dung tiếng Việt)
requirements.txt → requirements.txt (giữ nguyên)
.gitignore → .gitignore (giữ nguyên)
setup.py → setup.py (docstring tiếng Việt)

# Code files - Giữ nguyên tên, việt hóa comments
basic_singleton.py → basic_singleton.py (comments tiếng Việt)
demo_threading.py → demo_threading.py (docstrings tiếng Việt)
```

### Alternatives Considered
- **Đổi tất cả file sang tiếng Việt có dấu**: Rejected vì compatibility issues với filesystems, tools
- **Giữ tất cả tên tiếng Anh**: Rejected vì không đạt mục tiêu UX cho sinh viên Việt Nam
- **Mixed naming (có dấu + không dấu)**: Rejected vì thiếu nhất quán, gây confusion

## Quyết định 3: UTF-8 Encoding Strategy

### Quyết định
Đảm bảo tất cả file text sử dụng UTF-8 encoding với BOM (Byte Order Mark) optional.

### Rationale
- **UTF-8 là universal standard**: Hỗ trợ tiếng Việt và tất cả ký tự Unicode
- **Cross-platform compatibility**: Windows, macOS, Linux đều support UTF-8
- **Tool support**: Git, VS Code, PyCharm, Notepad++ đều default UTF-8
- **Python 3 default**: Python 3 mặc định đọc file source code là UTF-8 (PEP 3120)

### Implementation Guidelines
```python
# Python files - UTF-8 là default, không cần khai báo
# (Chỉ cần khai báo nếu dùng encoding khác)

# Khi đọc/ghi file văn bản
with open('file.txt', 'r', encoding='utf-8') as f:
    content = f.read()

with open('file.txt', 'w', encoding='utf-8') as f:
    f.write(content)
```

### Validation Plan
- Test mở tất cả file trên Windows (Notepad++), macOS (TextEdit), Linux (gedit, vim)
- Verify tiếng Việt có dấu hiển thị chính xác
- Check Python scripts run without encoding errors

### Alternatives Considered
- **UTF-8 with BOM**: Rejected vì BOM không cần thiết cho UTF-8, có thể gây issues với một số tools Unix
- **UTF-16**: Rejected vì tốn bộ nhớ gấp đôi, compatibility kém hơn UTF-8
- **Latin1/Windows-1258**: Rejected vì legacy encodings, không support full Unicode

## Quyết định 4: Comment/Docstring Guidelines

### Quyết định
Việt hóa tất cả comments và docstrings, sử dụng Google Style Python Docstrings format.

### Rationale
- **Readability**: Sinh viên đọc hiểu code nhanh hơn với comments tiếng Việt
- **Educational value**: Code này dùng cho học tập, comments chi tiết quan trọng
- **Google Style**: Rõ ràng, structured, được PyCharm/VS Code hỗ trợ tốt
- **Best practice**: Docstrings nên mô tả "what" và "why", không chỉ repeat code

### Template Examples

**Module docstring**:
```python
"""Module quản lý Singleton Pattern cơ bản.

Module này implement Singleton Pattern sử dụng class decorator.
Đây là cách đơn giản nhất để tạo Singleton trong Python.

Attributes:
    _instances (dict): Dictionary lưu các instance của Singleton classes
"""
```

**Class docstring**:
```python
class BasicSingleton:
    """Class Singleton cơ bản sử dụng decorator pattern.

    Class này đảm bảo chỉ có duy nhất một instance được tạo ra.
    Lần gọi đầu tiên tạo instance mới, các lần sau trả về instance đã tồn tại.

    Attributes:
        name (str): Tên của Singleton instance
        value (int): Giá trị số nguyên lưu trữ trong instance

    Example:
        >>> s1 = BasicSingleton()
        >>> s2 = BasicSingleton()
        >>> s1 is s2
        True
    """
```

**Function docstring**:
```python
def get_instance():
    """Lấy hoặc tạo Singleton instance.

    Nếu instance chưa tồn tại, tạo mới và lưu vào cache.
    Nếu đã tồn tại, trả về instance từ cache.

    Returns:
        BasicSingleton: Instance duy nhất của class

    Raises:
        RuntimeError: Nếu initialization thất bại
    """
```

**Inline comments**:
```python
# Kiểm tra xem instance đã tồn tại trong cache chưa
if cls not in _instances:
    # Tạo instance mới và lưu vào cache
    _instances[cls] = cls(*args, **kwargs)

# Trả về instance từ cache
return _instances[cls]
```

### Style Guidelines
- **Ngắn gọn và rõ ràng**: Tránh dài dòng, đi thẳng vào vấn đề
- **Thuật ngữ nhất quán**: Dùng cùng một từ cho cùng khái niệm (instance/đối tượng - chọn một)
- **Ví dụ khi cần**: Thêm example cho các hàm/class phức tạp
- **Type hints + docstring**: Kết hợp type hints (tiếng Anh) với docstring giải thích (tiếng Việt)

### Alternatives Considered
- **Numpy Style docstrings**: Rejected vì Google Style dễ đọc hơn cho educational code
- **Keep English comments**: Rejected vì không đạt mục tiêu localization
- **Mix English + Vietnamese**: Rejected vì thiếu nhất quán

## Quyết định 5: Reference Update Strategy

### Quyết định
Tạo script Python để tự động scan và update tất cả file references sau khi đổi tên.

### Rationale
- **Automation**: Manual update dễ miss references, gây broken links
- **Accuracy**: Script đảm bảo 100% references được tìm và update
- **Traceability**: Script log tất cả changes để review
- **Repeatability**: Có thể re-run nếu thêm files mới

### Reference Types to Update
1. **Markdown links**: `[text](path/to/file.md)`
2. **Import statements**: `from module import something` (nếu module rename - nhưng ta không rename)
3. **File path strings**: `"path/to/file.md"` trong code
4. **Documentation cross-references**: Relative links giữa các docs

### Script Approach
```python
# Pseudocode cho reference update script
file_renames = {
    "USER_GUIDE.md": "HUONG_DAN_SU_DUNG.md",
    "Doc/implementation_guide.md": "Doc/huong_dan_thuc_hien.md"
}

for old_name, new_name in file_renames.items():
    # Find all references in .md and .py files
    references = find_references(old_name)

    # Update each reference
    for ref in references:
        update_reference(ref, old_name, new_name)
        log_change(ref, old_name, new_name)
```

### Validation
- Run tests sau khi update để verify không có broken imports
- Check markdown rendering để verify links hoạt động
- Manual review của log file để confirm changes

### Alternatives Considered
- **Manual search-replace**: Rejected vì error-prone, không scalable
- **Git rename tracking**: Rejected vì Git chỉ track file renames, không update references
- **IDE refactoring tools**: Rejected vì không xử lý được markdown links và custom file references

## Best Practices Summary

### Do's ✅
- Giữ thuật ngữ kỹ thuật tiếng Anh (Singleton, thread-safe, etc.)
- Đổi tên doc files sang tiếng Việt không dấu UPPER_SNAKE_CASE
- Giữ tên standard files (README.md, requirements.txt)
- Giữ tên code files theo Python convention
- Dùng UTF-8 encoding cho tất cả files
- Việt hóa tất cả comments/docstrings với Google Style
- Update tất cả references sau rename
- Test thoroughly trên multiple platforms

### Don'ts ❌
- Không dịch thuật ngữ kỹ thuật (Singleton → Đơn thể ❌)
- Không dùng tiếng Việt có dấu trong file names
- Không đổi tên standard files (README.md → DOC_ME.md ❌)
- Không đổi tên Python module files
- Không dùng encoding khác UTF-8
- Không để comments tiếng Anh trong code
- Không quên update file references
- Không skip validation testing

## Implementation Checklist

Phase 1: Preparation
- [ ] Audit tất cả files cần việt hóa
- [ ] Tạo mapping table: old names → new names
- [ ] Backup current state (Git commit)

Phase 2: Content Localization
- [ ] Việt hóa README.md content
- [ ] Việt hóa tất cả files trong Doc/
- [ ] Việt hóa comments/docstrings trong Source/
- [ ] Việt hóa comments trong Executable/
- [ ] Việt hóa comments trong tests/
- [ ] Review files đã việt hóa

Phase 3: File Renaming
- [ ] Rename documentation files theo mapping
- [ ] Verify UTF-8 encoding cho tất cả files
- [ ] Run reference update script
- [ ] Verify không có broken references

Phase 4: Validation
- [ ] Test files hiển thị đúng trên Windows/Mac/Linux
- [ ] Run pytest để verify code vẫn hoạt động
- [ ] Check markdown rendering
- [ ] Manual review một số files mẫu
- [ ] Get feedback từ sinh viên Việt Nam

## Conclusion

Approach này cân bằng giữa:
- **Usability**: Sinh viên Việt Nam đọc hiểu dễ dàng
- **Technical correctness**: Giữ standards và conventions
- **Maintainability**: Dễ maintain và update trong tương lai
- **Compatibility**: Hoạt động tốt trên mọi platforms và tools

Tất cả quyết định được document rõ ràng để team có thể reference và maintain consistency trong tương lai.
