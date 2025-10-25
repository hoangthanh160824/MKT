# Quickstart: Việt hóa Codebase

**Feature**: 003-vietnamese-codebase-localization
**Ngày**: 2025-10-25

## Tổng quan

Hướng dẫn nhanh để thực hiện việt hóa codebase từ đầu đến cuối. Guide này dành cho developers thực hiện localization task.

## Prerequisites

- Python 3.8+ đã cài đặt
- Git (nếu muốn preserve history với `git mv`)
- Text editor hỗ trợ UTF-8 (VS Code, PyCharm, Notepad++)
- pytest đã cài đặt (cho testing): `pip install pytest`

## Quick Start (5 bước)

### Bước 1: Chuẩn bị (5 phút)

```bash
# Clone hoặc checkout feature branch
git checkout 003-vietnamese-codebase-localization

# Tạo backup toàn bộ project
cp -r /home/thanh/bao_cao_mau_thiet_ke /home/thanh/bao_cao_mau_thiet_ke.backup

# Hoặc commit current state
git add .
git commit -m "Backup before localization"
```

**Output**: Backup an toàn của codebase gốc.

---

### Bước 2: Việt hóa Tài liệu (2-3 giờ)

**Files cần việt hóa** (theo thứ tự ưu tiên):

1. **README.md** (giữ tên, việt hóa nội dung):
   - Mở file
   - Dịch tất cả văn bản sang tiếng Việt
   - GIỮ NGUYÊN: code blocks, thuật ngữ (Singleton, Design Pattern), file paths
   - Verify markdown syntax vẫn đúng

2. **HUONG_DAN_SU_DUNG.md** (đã có sẵn):
   - Review content hiện tại
   - Verify thuật ngữ nhất quán
   - Update nếu cần

3. **BAO_CAO_SINGLETON_TIENG_VIET.md** (đã có sẵn):
   - Review content hiện tại
   - Verify thuật ngữ nhất quán
   - Update nếu cần

4. **Doc/implementation_guide.md** → **Doc/HUONG_DAN_THUC_HIEN.md**:
   - Việt hóa nội dung
   - Sau đó rename file (Bước 4)

5. **Các files khác trong Doc/**:
   ```bash
   # List all markdown files trong Doc/
   find Doc/ -name "*.md"

   # Việt hóa từng file
   ```

**Checklist mỗi file**:
- [ ] Nội dung chính bằng tiếng Việt
- [ ] Thuật ngữ kỹ thuật giữ nguyên tiếng Anh
- [ ] Code blocks không bị thay đổi
- [ ] Markdown syntax valid
- [ ] UTF-8 encoding (check bằng `file -i filename.md`)

**Tips**:
- Dùng find/replace với caution - avoid replace technical terms
- Dùng markdown preview để verify formatting
- Keep style consistent (formal/informal tone)

---

### Bước 3: Việt hóa Code Comments (2-3 giờ)

**Files cần việt hóa** (trong Source/, Executable/, tests/):

**Approach**:
1. **Mở file Python**
2. **Tìm docstrings** (triple quotes `"""..."""`):
   - Module-level docstring (đầu file)
   - Class docstrings
   - Function/method docstrings
   - Dịch sang tiếng Việt theo Google Style
3. **Tìm inline comments** (`# ...`):
   - Dịch sang tiếng Việt
   - Giữ comments ngắn gọn và rõ ràng
4. **GIỮ NGUYÊN**:
   - Code logic
   - Variable/function/class names (tiếng Anh)
   - String literals trong code (trừ khi là user-facing messages)
   - Imports, decorators

**Example conversion**:

```python
# TRƯỚC
class BasicSingleton:
    """A basic Singleton implementation using decorator pattern.

    This ensures only one instance of the class is created.
    Subsequent calls return the existing instance.

    Attributes:
        name (str): The name of the singleton instance
        value (int): An integer value stored in the instance
    """

    def __init__(self, name):
        # Initialize the singleton with a name
        self.name = name
        self.value = 0

    def get_value(self):
        """Get the current value.

        Returns:
            int: The current value
        """
        return self.value

# SAU VIỆT HÓA
class BasicSingleton:
    """Class Singleton cơ bản sử dụng decorator pattern.

    Class này đảm bảo chỉ có duy nhất một instance được tạo ra.
    Các lần gọi sau trả về instance đã tồn tại.

    Attributes:
        name (str): Tên của Singleton instance
        value (int): Giá trị số nguyên lưu trong instance
    """

    def __init__(self, name):
        # Khởi tạo singleton với tên được chỉ định
        self.name = name
        self.value = 0

    def get_value(self):
        """Lấy giá trị hiện tại.

        Returns:
            int: Giá trị hiện tại
        """
        return self.value
```

**Files to process**:
```bash
# Source/
Source/singletons/basic_singleton.py
Source/singletons/metaclass_singleton.py
Source/singletons/thread_safe_singleton.py
Source/demos/demo_basic.py
Source/demos/demo_threading.py
Source/utils/logger.py

# Executable/
Executable/run_all_demos.py
Executable/run_basic_demo.py
Executable/run_threading_demo.py

# tests/
tests/__init__.py
tests/*.py (any test files)
```

**Validation sau mỗi file**:
```bash
# Check Python syntax
python -m py_compile Source/singletons/basic_singleton.py

# Run file để verify hoạt động
python Source/singletons/basic_singleton.py
```

---

### Bước 4: Đổi tên Files (30 phút)

**Files CẦN đổi tên** (custom documentation):

```bash
# Trong Doc/ directory
mv Doc/implementation_guide.md Doc/HUONG_DAN_THUC_HIEN.md

# Nếu có files khác cần rename
# mv Doc/old_name.md Doc/TEN_MOI_TIENG_VIET.md
```

**Files KHÔNG đổi tên** (standard files hoặc code):
- README.md ✅ (giữ tên chuẩn)
- requirements.txt ✅ (giữ tên chuẩn)
- .gitignore ✅ (giữ tên chuẩn)
- Tất cả .py files ✅ (Python module convention)
- BAO_CAO_SINGLETON_TIENG_VIET.md ✅ (đã đúng convention)
- HUONG_DAN_SU_DUNG.md ✅ (đã đúng convention)

**Quy tắc đặt tên mới**:
- Format: UPPER_SNAKE_CASE
- Không dấu (dùng chữ cái ASCII)
- Rõ nghĩa (phản ánh nội dung)
- Examples:
  - `USER_GUIDE.md` → `HUONG_DAN_SU_DUNG.md`
  - `API_REFERENCE.md` → `TAI_LIEU_THAM_KHAO_API.md`
  - `INSTALLATION.md` → `HUONG_DAN_CAI_DAT.md`

**Nếu dùng Git** (recommended):
```bash
git mv Doc/implementation_guide.md Doc/HUONG_DAN_THUC_HIEN.md
# Git sẽ preserve history
```

---

### Bước 5: Cập nhật References (30 phút)

**Tìm và update tất cả references đến renamed files**:

```bash
# Tìm markdown links
grep -r "implementation_guide.md" . --include="*.md"

# Update manually hoặc dùng sed
sed -i 's/implementation_guide\.md/HUONG_DAN_THUC_HIEN.md/g' README.md
```

**Types of references to check**:

1. **Markdown links** trong .md files:
   ```markdown
   [Implementation Guide](Doc/implementation_guide.md)
   ↓
   [Hướng dẫn Thực hiện](Doc/HUONG_DAN_THUC_HIEN.md)
   ```

2. **File path strings** trong Python code (nếu có):
   ```python
   doc_path = "Doc/implementation_guide.md"
   ↓
   doc_path = "Doc/HUONG_DAN_THUC_HIEN.md"
   ```

3. **Import statements** (không cần update vì không đổi tên .py files)

**Tools to help**:
```bash
# Find all references to a file
rg "implementation_guide.md" -l

# Or use grep
grep -r "implementation_guide.md" . --include="*.md" --include="*.py"

# After updating, verify no broken links
# (có thể dùng markdown linter hoặc manual check)
```

---

## Validation & Testing

### Bước 6: Validate Kết quả (30 phút)

#### 6.1 Encoding Check
```bash
# Verify tất cả files là UTF-8
find . -name "*.md" -o -name "*.py" | while read file; do
  file -i "$file" | grep -v "utf-8" && echo "NOT UTF-8: $file"
done

# Nếu có file không phải UTF-8, convert:
# iconv -f ISO-8859-1 -t UTF-8 file.txt -o file_utf8.txt
```

#### 6.2 Python Syntax Check
```bash
# Check tất cả Python files có valid syntax
find . -name "*.py" -exec python -m py_compile {} \;

# Nếu có syntax error, review file đó
```

#### 6.3 Run Tests
```bash
# Run pytest để verify functionality không bị break
pytest tests/

# Nếu có test fail, review changes
```

#### 6.4 Run Demos
```bash
# Test các demo scripts vẫn hoạt động
python Executable/run_basic_demo.py
python Executable/run_threading_demo.py
python Executable/run_all_demos.py

# Verify output hợp lý
```

#### 6.5 Markdown Rendering Check
```bash
# Mở các .md files trong markdown viewer/editor
# Verify:
# - Vietnamese characters hiển thị đúng
# - Code blocks render correctly
# - Links hoạt động (không broken)

# Tools: VS Code markdown preview, Typora, GitHub preview
```

#### 6.6 Cross-Platform Check (nếu có access)
- **Windows**: Mở files trong Notepad++, verify encoding
- **macOS**: Mở files trong TextEdit, verify display
- **Linux**: Mở files trong gedit/vim, verify display

---

## Troubleshooting

### Issue 1: Encoding errors khi mở file
**Triệu chứng**: Ký tự tiếng Việt hiển thị sai (�, ???, etc.)

**Solution**:
```bash
# Check encoding
file -i problematic_file.md

# Convert to UTF-8 nếu cần
iconv -f ISO-8859-1 -t UTF-8 problematic_file.md -o fixed_file.md
mv fixed_file.md problematic_file.md
```

### Issue 2: Python syntax error sau việt hóa
**Triệu chứng**: `SyntaxError` khi run Python file

**Nguyên nhân thường gặp**:
- Việt hóa nhầm string trong code (chỉ nên việt hóa comments/docstrings)
- Quote character trong comment gây conflict với string literal

**Solution**:
```bash
# Review git diff để xem thay đổi gì
git diff Source/problematic_file.py

# Revert changes và việt hóa cẩn thận hơn
```

### Issue 3: Broken links sau rename
**Triệu chứng**: Click vào link trong markdown → file not found

**Solution**:
```bash
# Tìm tất cả references đến old filename
rg "old_filename.md" -l

# Update manually
```

### Issue 4: Git conflicts khi merge
**Triệu chứng**: Merge conflicts với main branch

**Solution**:
```bash
# Resolve conflicts một cách cẩn thận
# Prefer Vietnamese version từ localization branch
# But verify không làm mất code changes từ main
```

---

## Checklist Hoàn chỉnh

### Pre-Implementation
- [ ] Đã đọc spec.md và plan.md
- [ ] Đã backup codebase
- [ ] Đã checkout feature branch
- [ ] Đã review technical terms list

### Implementation
- [ ] README.md việt hóa ✅
- [ ] HUONG_DAN_SU_DUNG.md reviewed ✅
- [ ] BAO_CAO_SINGLETON_TIENG_VIET.md reviewed ✅
- [ ] Doc/*.md files việt hóa ✅
- [ ] Source/*.py comments việt hóa ✅
- [ ] Executable/*.py comments việt hóa ✅
- [ ] tests/*.py comments việt hóa ✅
- [ ] Files renamed theo convention ✅
- [ ] References updated ✅

### Validation
- [ ] UTF-8 encoding verified ✅
- [ ] Python syntax check passed ✅
- [ ] pytest tests passed ✅
- [ ] Demos run successfully ✅
- [ ] Markdown renders correctly ✅
- [ ] No broken links ✅
- [ ] Cross-platform tested (nếu có access) ✅

### Finalization
- [ ] Git commit với clear message ✅
- [ ] Update CLAUDE.md nếu cần ✅
- [ ] Create PR (nếu có main branch) ✅
- [ ] Get review từ sinh viên Việt Nam ✅

---

## Timeline Estimate

| Task | Time | Notes |
|------|------|-------|
| Bước 1: Preparation | 5 phút | Quick backup |
| Bước 2: Document localization | 2-3 giờ | Depends on content volume |
| Bước 3: Code comments | 2-3 giờ | ~15 Python files |
| Bước 4: File renaming | 30 phút | Few files to rename |
| Bước 5: Update references | 30 phút | Automated search/replace |
| Bước 6: Validation | 30 phút | Run tests + manual checks |
| **Total** | **6-8 giờ** | 1-2 working days |

---

## Tips for Success

✅ **Do**:
- Work systematically (một bước một)
- Commit frequently (sau mỗi file hoặc nhóm files)
- Test early và often
- Use tools (regex, find/replace) nhưng với caution
- Keep technical terms consistent
- Review changes trước khi commit

❌ **Don't**:
- Rush through - quality > speed
- Change code logic while localizing
- Forget to update references sau rename
- Skip validation steps
- Use machine translation blindly (review output!)

---

## Success Criteria

Localization thành công khi:
- ✅ Tất cả documents bằng tiếng Việt (thuật ngữ giữ nguyên)
- ✅ Tất cả code comments/docstrings bằng tiếng Việt
- ✅ Files renamed đúng convention
- ✅ Không có broken links/references
- ✅ Python tests pass
- ✅ UTF-8 encoding correct
- ✅ Sinh viên Việt Nam feedback positive

---

## Next Steps

Sau khi hoàn thành localization:
1. Create Pull Request (nếu có main branch)
2. Get feedback từ sinh viên Việt Nam (target users)
3. Iterate based on feedback
4. Merge to main branch
5. Update documentation về localization process (cho future reference)

---

## Need Help?

- **Spec questions**: Xem `spec.md`
- **Technical details**: Xem `research.md`, `data-model.md`
- **Workflow questions**: Xem `contracts/localization_workflow.md`
- **Issues**: Check Troubleshooting section hoặc tạo issue trong repo
