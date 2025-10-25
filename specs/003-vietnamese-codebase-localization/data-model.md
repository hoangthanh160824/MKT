# Data Model: Việt hóa Codebase

**Feature**: 003-vietnamese-codebase-localization
**Ngày**: 2025-10-25

## Tổng quan

Tính năng việt hóa codebase không có traditional data model (database entities) vì đây là content transformation task. Tuy nhiên, ta cần định nghĩa các "entities" liên quan đến files và content để hệ thống hóa quá trình việt hóa.

## Content Entities

### 1. DocumentFile (File Tài liệu)

**Mô tả**: File markdown chứa documentation cần việt hóa toàn bộ nội dung.

**Attributes**:
- `original_path` (string): Đường dẫn file gốc (ví dụ: "README.md", "Doc/implementation_guide.md")
- `new_path` (string, optional): Đường dẫn mới nếu file được rename (ví dụ: "HUONG_DAN_THUC_HIEN.md")
- `content_type` (enum): Loại nội dung - "markdown", "text"
- `is_standard_file` (boolean): True nếu là file chuẩn (README.md, .gitignore) - không đổi tên
- `localization_status` (enum): "pending", "in_progress", "completed", "reviewed"

**Validation Rules**:
- `original_path` phải tồn tại trong filesystem
- Nếu `is_standard_file = true`, thì `new_path` phải giống `original_path`
- Nếu `new_path` khác `original_path`, phải theo format UPPER_SNAKE_CASE, không dấu
- File phải có encoding UTF-8

**Examples**:
```yaml
# File chuẩn - giữ tên, việt hóa content
- original_path: "README.md"
  new_path: "README.md"
  content_type: "markdown"
  is_standard_file: true
  localization_status: "pending"

# File tự tạo - đổi tên và việt hóa content
- original_path: "Doc/implementation_guide.md"
  new_path: "Doc/HUONG_DAN_THUC_HIEN.md"
  content_type: "markdown"
  is_standard_file: false
  localization_status: "pending"

# File đã có sẵn bằng tiếng Việt - cần review
- original_path: "BAO_CAO_SINGLETON_TIENG_VIET.md"
  new_path: "BAO_CAO_SINGLETON_TIENG_VIET.md"
  content_type: "markdown"
  is_standard_file: false
  localization_status: "completed"
```

### 2. CodeFile (File Mã nguồn)

**Mô tả**: File Python (.py) chứa code, cần việt hóa comments và docstrings.

**Attributes**:
- `file_path` (string): Đường dẫn file (ví dụ: "Source/singletons/basic_singleton.py")
- `module_name` (string): Python module name (ví dụ: "singletons.basic_singleton")
- `has_docstrings` (boolean): File có docstrings cần việt hóa
- `has_inline_comments` (boolean): File có inline comments cần việt hóa
- `localization_status` (enum): "pending", "in_progress", "completed", "reviewed"
- `line_count` (int): Tổng số dòng để estimate effort

**Validation Rules**:
- `file_path` phải tồn tại và có extension .py
- `module_name` không đổi sau việt hóa
- File phải có encoding UTF-8 (Python 3 default)
- Python syntax phải valid sau việt hóa (chỉ đổi strings trong comments/docstrings)

**Examples**:
```yaml
- file_path: "Source/singletons/basic_singleton.py"
  module_name: "singletons.basic_singleton"
  has_docstrings: true
  has_inline_comments: true
  localization_status: "pending"
  line_count: 85

- file_path: "Executable/run_all_demos.py"
  module_name: "run_all_demos"
  has_docstrings: true
  has_inline_comments: false
  localization_status: "pending"
  line_count: 42
```

### 3. TechnicalTerm (Thuật ngữ Kỹ thuật)

**Mô tả**: Thuật ngữ chuyên ngành cần giữ nguyên tiếng Anh trong quá trình việt hóa.

**Attributes**:
- `term` (string): Thuật ngữ tiếng Anh (ví dụ: "Singleton Pattern")
- `category` (enum): Loại thuật ngữ - "design_pattern", "threading", "programming", "tool"
- `should_preserve` (boolean): Luôn true - dùng để validation
- `explanation_vi` (string, optional): Giải thích ngắn bằng tiếng Việt nếu cần

**Validation Rules**:
- `term` phải là tiếng Anh (không có ký tự tiếng Việt)
- `should_preserve` luôn = true
- Thuật ngữ phải consistent across tất cả files

**Examples**:
```yaml
- term: "Singleton Pattern"
  category: "design_pattern"
  should_preserve: true
  explanation_vi: "Mẫu thiết kế đảm bảo class chỉ có một instance duy nhất"

- term: "thread-safe"
  category: "threading"
  should_preserve: true
  explanation_vi: "An toàn khi sử dụng với đa luồng"

- term: "pytest"
  category: "tool"
  should_preserve: true
  explanation_vi: null
```

### 4. FileReference (Tham chiếu File)

**Mô tả**: Reference từ file này sang file khác, cần update sau khi đổi tên.

**Attributes**:
- `source_file` (string): File chứa reference
- `target_file` (string): File được reference đến
- `reference_type` (enum): Loại reference - "markdown_link", "import_statement", "file_path_string"
- `line_number` (int): Dòng chứa reference
- `original_text` (string): Text gốc của reference
- `updated_text` (string, nullable): Text sau khi update (null nếu chưa update)
- `update_status` (enum): "pending", "completed", "skipped"

**Validation Rules**:
- `source_file` và `target_file` phải tồn tại
- Sau update, `updated_text` phải point đến đúng file mới
- `line_number` phải valid (> 0, <= total lines)

**Examples**:
```yaml
# Markdown link cần update
- source_file: "README.md"
  target_file: "Doc/implementation_guide.md"
  reference_type: "markdown_link"
  line_number: 15
  original_text: "[Implementation Guide](Doc/implementation_guide.md)"
  updated_text: "[Hướng dẫn Thực hiện](Doc/HUONG_DAN_THUC_HIEN.md)"
  update_status: "completed"

# Import statement - không cần update vì không đổi tên code files
- source_file: "Executable/run_all_demos.py"
  target_file: "Source/demos/demo_basic.py"
  reference_type: "import_statement"
  line_number: 3
  original_text: "from demos.demo_basic import BasicDemo"
  updated_text: null
  update_status: "skipped"
```

## State Transitions

### DocumentFile Status Flow
```
pending → in_progress → completed → reviewed
   ↑          ↓
   └──────────┘ (nếu phát hiện issues trong review)
```

### CodeFile Status Flow
```
pending → in_progress → completed → reviewed
   ↑          ↓
   └──────────┘ (nếu syntax error hoặc test fail)
```

### FileReference Update Flow
```
pending → completed
   ↓
   └─→ skipped (nếu không cần update)
```

## Relationships

```
DocumentFile (1) ←── (N) FileReference
     ↓ references
     ↓
DocumentFile (N)

CodeFile (1) ←── (N) FileReference
     ↓ may reference
     ↓
DocumentFile/CodeFile (N)

TechnicalTerm (N) ←── used in ───→ (N) DocumentFile
                 ←── used in ───→ (N) CodeFile
```

## Data Validation Requirements

### Pre-Localization Validation
- [ ] Tất cả `DocumentFile.original_path` tồn tại
- [ ] Tất cả `CodeFile.file_path` tồn tại và có valid Python syntax
- [ ] Tất cả files có UTF-8 encoding
- [ ] Không có duplicate `new_path` values
- [ ] `TechnicalTerm` list đầy đủ và consistent

### Post-Localization Validation
- [ ] Tất cả `localization_status` = "completed" hoặc "reviewed"
- [ ] Tất cả `FileReference.update_status` = "completed" hoặc "skipped"
- [ ] File renames thành công (new files tồn tại, old files không tồn tại hoặc đã moved)
- [ ] Không có broken references (tất cả links/imports hoạt động)
- [ ] Python tests pass (verify code comments không break syntax)
- [ ] Markdown renders correctly (verify Vietnamese characters hiển thị đúng)

## Implementation Notes

### Storage Format
Vì đây là one-time localization task (không phải persistent app), data có thể store dưới dạng:
- **YAML/JSON config file**: Map file paths, rename rules, validation checklist
- **CSV spreadsheet**: Tracking progress cho manual review
- **Python dataclasses**: Trong automation scripts

Ví dụ YAML config:
```yaml
# localization_config.yaml
document_files:
  - original: "README.md"
    new: "README.md"
    is_standard: true

  - original: "Doc/implementation_guide.md"
    new: "Doc/HUONG_DAN_THUC_HIEN.md"
    is_standard: false

code_files:
  - path: "Source/singletons/basic_singleton.py"
    module: "singletons.basic_singleton"

technical_terms:
  - "Singleton Pattern"
  - "thread-safe"
  - "Design Pattern"
  - "metaclass"
```

### Automation Scripts
Các scripts cần implement:
1. **validate_config.py**: Validate config file trước khi bắt đầu
2. **localize_documents.py**: Việt hóa document files (có thể semi-automatic với review)
3. **localize_code_comments.py**: Việt hóa code comments/docstrings
4. **rename_files.py**: Đổi tên files theo mapping
5. **update_references.py**: Update tất cả file references
6. **validate_output.py**: Validate kết quả sau localization

## Conclusion

Mặc dù không có traditional database schema, việc structure "data model" cho content entities giúp:
- **Systematic approach**: Clear checklist về những gì cần làm
- **Trackable progress**: Biết đang ở đâu trong process
- **Validation**: Đảm bảo không miss files hoặc references
- **Automation**: Dễ dàng viết scripts dựa trên structured data
