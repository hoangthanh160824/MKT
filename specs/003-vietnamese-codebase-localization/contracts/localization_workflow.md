# Localization Workflow Contract

**Feature**: 003-vietnamese-codebase-localization
**Ngày**: 2025-10-25

## Overview

Đây là "contract" định nghĩa workflow và interfaces cho quá trình việt hóa. Vì đây không phải REST API hay service, "contract" ở đây là agreement về process, input/output của các automation scripts, và validation rules.

## Workflow Stages

### Stage 1: Preparation & Validation

**Input**:
- Current codebase state
- `localization_config.yaml` file

**Process**:
```bash
python scripts/validate_config.py localization_config.yaml
```

**Output**:
- Validation report: `validation_report.txt`
- Exit code: 0 (success) hoặc 1 (failure)

**Success Criteria**:
- Tất cả files trong config tồn tại
- Không có duplicate target filenames
- Tất cả files có UTF-8 encoding
- Technical terms list hoàn chỉnh

**Contract**:
```yaml
# Input: localization_config.yaml
document_files:
  - original: string (file path)
    new: string (file path)
    is_standard: boolean

code_files:
  - path: string (file path)
    module: string (Python module name)

technical_terms: list[string]

# Output: validation_report.txt
status: "PASS" | "FAIL"
timestamp: ISO-8601 datetime
issues: list[string] (empty nếu PASS)
file_count:
  documents: int
  code_files: int
```

---

### Stage 2: Document Localization

**Input**:
- `localization_config.yaml`
- Original markdown files
- Technical terms list

**Process**:
```bash
python scripts/localize_documents.py \
  --config localization_config.yaml \
  --output-dir localized_docs/ \
  --dry-run  # Review trước khi apply
```

**Output**:
- Localized markdown files trong `localized_docs/`
- Localization log: `document_localization.log`

**Success Criteria**:
- Tất cả document files được việt hóa
- Technical terms giữ nguyên tiếng Anh
- UTF-8 encoding preserved
- Markdown syntax valid

**Contract**:
```yaml
# Script arguments
--config: path to YAML config
--output-dir: path to output directory
--dry-run: boolean flag (optional)
--preserve-terms: path to terms list (optional, default from config)

# Log format (document_localization.log)
- file: string (original file path)
  status: "completed" | "failed" | "skipped"
  changes_count: int (số thay đổi)
  preserved_terms: list[string] (terms được giữ nguyên)
  error: string | null (nếu failed)
```

---

### Stage 3: Code Comment Localization

**Input**:
- `localization_config.yaml`
- Python source files
- Technical terms list

**Process**:
```bash
python scripts/localize_code_comments.py \
  --config localization_config.yaml \
  --dry-run  # Review trước khi apply
```

**Output**:
- Modified Python files (in-place hoặc backup)
- Localization log: `code_localization.log`

**Success Criteria**:
- Tất cả comments/docstrings được việt hóa
- Code logic không thay đổi
- Python syntax valid (pass `python -m py_compile`)
- Technical terms giữ nguyên

**Contract**:
```yaml
# Script arguments
--config: path to YAML config
--backup: boolean flag (create .bak files)
--dry-run: boolean flag
--check-syntax: boolean flag (validate Python syntax after)

# Log format (code_localization.log)
- file: string (Python file path)
  status: "completed" | "failed" | "skipped"
  docstrings_updated: int
  comments_updated: int
  syntax_valid: boolean
  error: string | null
```

---

### Stage 4: File Renaming

**Input**:
- `localization_config.yaml`
- Localized files (đã việt hóa content)

**Process**:
```bash
python scripts/rename_files.py \
  --config localization_config.yaml \
  --dry-run  # Preview renames trước khi execute
```

**Output**:
- Renamed files
- Rename log: `file_renames.log`

**Success Criteria**:
- Files được rename theo mapping
- Standard files không bị rename
- Không có file name conflicts
- Git history preserved (sử dụng `git mv` nếu trong Git repo)

**Contract**:
```yaml
# Script arguments
--config: path to YAML config
--dry-run: boolean flag
--use-git-mv: boolean flag (use git mv instead of regular mv)

# Log format (file_renames.log)
- original: string (old file path)
  new: string (new file path)
  status: "completed" | "failed" | "skipped"
  reason: string (why skipped, if applicable)
  error: string | null
```

---

### Stage 5: Reference Update

**Input**:
- `localization_config.yaml`
- Renamed files mapping
- All files trong repo (để scan references)

**Process**:
```bash
python scripts/update_references.py \
  --config localization_config.yaml \
  --renames-log file_renames.log \
  --dry-run
```

**Output**:
- Updated files (với references corrected)
- Update log: `reference_updates.log`

**Success Criteria**:
- Tất cả markdown links point to correct files
- Import statements vẫn hoạt động (nếu có Python modules renamed)
- File path strings updated
- Không có broken links

**Contract**:
```yaml
# Script arguments
--config: path to YAML config
--renames-log: path to rename log from Stage 4
--dry-run: boolean flag
--file-types: list[string] (extensions to scan, default: .md, .py)

# Log format (reference_updates.log)
- source_file: string
  target_file: string (old path)
  new_target: string (new path)
  line_number: int
  reference_type: "markdown_link" | "import" | "path_string"
  status: "updated" | "skipped" | "failed"
  original_text: string
  updated_text: string
  error: string | null
```

---

### Stage 6: Final Validation

**Input**:
- Localized và renamed codebase
- All previous logs

**Process**:
```bash
python scripts/validate_output.py \
  --config localization_config.yaml \
  --all-logs logs/

# Run tests
pytest tests/

# Check markdown rendering
python scripts/check_markdown_rendering.py
```

**Output**:
- Final validation report: `final_validation.txt`
- Test results
- Rendering check results

**Success Criteria**:
- Tất cả files có UTF-8 encoding
- Không có broken references
- Python tests pass
- Markdown renders correctly
- Vietnamese characters hiển thị đúng

**Contract**:
```yaml
# Output: final_validation.txt
status: "PASS" | "FAIL"
timestamp: ISO-8601 datetime
checks:
  encoding_check:
    status: "PASS" | "FAIL"
    issues: list[string]

  reference_check:
    status: "PASS" | "FAIL"
    broken_links: list[string]

  test_check:
    status: "PASS" | "FAIL"
    failed_tests: list[string]

  rendering_check:
    status: "PASS" | "FAIL"
    encoding_errors: list[string]

summary:
  total_files_localized: int
  total_files_renamed: int
  total_references_updated: int
  total_issues: int
```

## Script Interfaces

### Common Arguments (tất cả scripts)

```bash
--verbose, -v          # Enable verbose output
--quiet, -q            # Suppress non-error output
--log-file PATH        # Custom log file path
--help, -h             # Show help message
```

### Common Exit Codes

```
0   - Success
1   - General error
2   - Configuration error
3   - Validation error
4   - File operation error
5   - Syntax error (for code localization)
```

## Error Handling

### Script Failure Scenarios

**Stage 1 (Validation) Failure**:
- **Issue**: Config file không tồn tại hoặc invalid YAML
- **Action**: Fix config file, re-run validation

**Stage 2 (Document Localization) Failure**:
- **Issue**: Markdown file có syntax error sau localization
- **Action**: Review affected file, manual fix, re-run

**Stage 3 (Code Localization) Failure**:
- **Issue**: Python syntax error sau việt hóa comment
- **Action**: Review affected file (có thể do comment trong string literal), manual fix

**Stage 4 (Rename) Failure**:
- **Issue**: File name conflict hoặc permission denied
- **Action**: Resolve conflict (rename khác), check permissions

**Stage 5 (Reference Update) Failure**:
- **Issue**: Không tìm thấy reference hoặc regex match sai
- **Action**: Review log, manual fix references, re-run

**Stage 6 (Validation) Failure**:
- **Issue**: Tests fail hoặc broken links detected
- **Action**: Review failed tests/links, fix issues, re-run validation

## Rollback Strategy

Mỗi stage nên có khả năng rollback:

```bash
# Backup trước mỗi stage
python scripts/create_backup.py --stage 2 --output backups/stage2.tar.gz

# Rollback nếu có issues
python scripts/rollback.py --stage 2 --backup backups/stage2.tar.gz
```

**Backup Contract**:
```yaml
# Backup metadata (backup_metadata.json)
stage: int (1-6)
timestamp: ISO-8601 datetime
files_included: list[string]
size_bytes: int
checksum: string (SHA256)
```

## Testing Contract

### Unit Tests
```python
# tests/test_localization.py

def test_document_localization():
    """Verify document được việt hóa correctly."""
    # Given: English markdown file
    # When: Run localization
    # Then: Output tiếng Việt với technical terms preserved

def test_technical_terms_preserved():
    """Verify thuật ngữ kỹ thuật không bị dịch."""
    # Given: Document with "Singleton Pattern"
    # When: Run localization
    # Then: "Singleton Pattern" giữ nguyên

def test_file_rename():
    """Verify files renamed theo rules."""
    # Given: "USER_GUIDE.md"
    # When: Run rename
    # Then: "HUONG_DAN_SU_DUNG.md" tồn tại

def test_reference_update():
    """Verify references updated after rename."""
    # Given: Link to old filename
    # When: Run update
    # Then: Link points to new filename
```

### Integration Tests
```python
def test_end_to_end_localization():
    """Test toàn bộ workflow từ đầu đến cuối."""
    # Given: Fresh codebase
    # When: Run all stages
    # Then: Output fully localized, tests pass, no broken links
```

## Manual Review Checklist

Sau khi automation hoàn thành, manual review cần check:

- [ ] Sample 10% documents - verify translation quality
- [ ] Sample 10% code files - verify comment/docstring quality
- [ ] Check tất cả renamed files - verify naming convention
- [ ] Test mở files trên Windows/Mac/Linux - verify encoding
- [ ] Review git diff - verify changes reasonable
- [ ] Run demos - verify functionality không bị break
- [ ] Check documentation rendering - verify formatting OK

## Conclusion

Contract này đảm bảo:
- **Clear interfaces**: Mỗi script có input/output rõ ràng
- **Trackable progress**: Logs cho mỗi stage
- **Validation gates**: Checks tại mỗi stage
- **Error handling**: Clear failure scenarios và recovery
- **Rollback capability**: Có thể undo nếu có issues
