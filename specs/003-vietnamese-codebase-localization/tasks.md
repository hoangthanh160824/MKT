# Tasks: Việt hóa Codebase

**Feature**: 003-vietnamese-codebase-localization
**Branch**: `003-vietnamese-codebase-localization`
**Created**: 2025-10-25

## Overview

Tasks để việt hóa toàn bộ codebase cho sinh viên Việt Nam. Tasks được tổ chức theo user stories (P1, P2, P3) để đảm bảo mỗi story có thể implement và test độc lập.

**Total Tasks**: 32
**Estimated Time**: 6-8 giờ (1-2 ngày làm việc)

## Implementation Strategy

**MVP Scope** (User Story 1 only):
- Việt hóa tất cả markdown documentation
- Review files tiếng Việt đã có
- Deliverable: Sinh viên có thể đọc hiểu tài liệu dự án ngay lập tức

**Incremental Delivery**:
1. **Phase 3 (US1)**: Document localization → MVP ready
2. **Phase 4 (US2)**: File renaming → Improved navigation
3. **Phase 5 (US3)**: Code comments → Enhanced learning experience

---

## Phase 1: Setup & Preparation

**Goal**: Chuẩn bị môi trường và tools cho localization task.

- [ ] T001 Verify Python 3.8+ installation with `python --version`
- [ ] T002 Verify pytest installation with `pytest --version`, install if missing
- [ ] T003 Create backup of current codebase to `/home/thanh/bao_cao_mau_thiet_ke.backup`
- [ ] T004 Commit current state with `git commit -m "Backup before localization"`
- [ ] T005 Create technical terms reference list in `/home/thanh/bao_cao_mau_thiet_ke/specs/003-vietnamese-codebase-localization/TECHNICAL_TERMS.md`

**Completion Criteria**:
- ✅ Backup exists và accessible
- ✅ Git commit successful
- ✅ Technical terms list has at least 20 terms (Singleton, Design Pattern, thread-safe, etc.)

---

## Phase 2: Foundational Tasks

**Goal**: Setup cơ sở hạ tầng và validation tools trước khi bắt đầu localization.

- [ ] T006 [P] Audit all markdown files and list in audit log at `specs/003-vietnamese-codebase-localization/audit_markdown.txt`
- [ ] T007 [P] Audit all Python files and list in audit log at `specs/003-vietnamese-codebase-localization/audit_python.txt`
- [ ] T008 [P] Verify all existing files have UTF-8 encoding using `file -i` command
- [ ] T009 Create file rename mapping table in `specs/003-vietnamese-codebase-localization/rename_mapping.yaml`

**Completion Criteria**:
- ✅ Audit logs show complete file inventory
- ✅ All files confirmed UTF-8 or identified for conversion
- ✅ Rename mapping defined for Doc/ files

---

## Phase 3: User Story 1 - Đọc tài liệu dự án bằng tiếng Việt (P1)

**Story Goal**: Sinh viên có thể đọc và hiểu tất cả tài liệu dự án bằng tiếng Việt.

**Independent Test Criteria**:
- Mở bất kỳ markdown file nào → Nội dung tiếng Việt
- Technical terms (Singleton, Design Pattern) giữ nguyên tiếng Anh
- Markdown syntax valid và render correctly
- Vietnamese characters hiển thị đúng trên VS Code/editors

### US1: Localize Core Documentation

- [ ] T010 [P] [US1] Localize README.md content to Vietnamese, preserve technical terms, save to `/home/thanh/bao_cao_mau_thiet_ke/README.md`
- [ ] T011 [P] [US1] Review HUONG_DAN_SU_DUNG.md at `/home/thanh/bao_cao_mau_thiet_ke/HUONG_DAN_SU_DUNG.md`, verify terminology consistency
- [ ] T012 [P] [US1] Review BAO_CAO_SINGLETON_TIENG_VIET.md at `/home/thanh/bao_cao_mau_thiet_ke/BAO_CAO_SINGLETON_TIENG_VIET.md`, update if needed

### US1: Localize Doc/ Directory Files

- [ ] T013 [P] [US1] Localize Doc/README.md content to Vietnamese at `/home/thanh/bao_cao_mau_thiet_ke/Doc/README.md`
- [ ] T014 [P] [US1] Localize Doc/implementation_guide.md content to Vietnamese at `/home/thanh/bao_cao_mau_thiet_ke/Doc/implementation_guide.md`
- [ ] T015 [P] [US1] Localize Doc/usage_guide.md content to Vietnamese at `/home/thanh/bao_cao_mau_thiet_ke/Doc/usage_guide.md`
- [ ] T016 [P] [US1] Localize Doc/references.md content to Vietnamese at `/home/thanh/bao_cao_mau_thiet_ke/Doc/references.md`
- [ ] T017 [P] [US1] Localize Doc/singleton_pattern.md content to Vietnamese at `/home/thanh/bao_cao_mau_thiet_ke/Doc/singleton_pattern.md`

### US1: Validation

- [ ] T018 [US1] Verify all localized markdown files have valid syntax using markdown linter
- [ ] T019 [US1] Verify UTF-8 encoding for all .md files with `find . -name "*.md" -exec file -i {} \;`
- [ ] T020 [US1] Manual review sample: Open 3 random .md files in VS Code, verify Vietnamese renders correctly

**US1 Completion Criteria**:
- ✅ 100% markdown files have Vietnamese content
- ✅ Technical terms preserved (Singleton, Design Pattern, Git, Python)
- ✅ All markdown syntax valid
- ✅ Vietnamese characters display correctly
- ✅ **MVP READY**: Sinh viên có thể đọc tài liệu

---

## Phase 4: User Story 2 - Tìm file dựa trên tên tiếng Việt (P2)

**Story Goal**: Sinh viên có thể tìm và navigate files dễ dàng với tên tiếng Việt.

**Independent Test Criteria**:
- List directory → File names phản ánh nội dung bằng tiếng Việt
- Standard files (README.md) giữ nguyên tên
- Python files (.py) giữ nguyên tên
- All renamed files accessible và links updated

### US2: Rename Documentation Files

- [ ] T021 [P] [US2] Rename Doc/implementation_guide.md to Doc/HUONG_DAN_THUC_HIEN.md using `git mv`
- [ ] T022 [P] [US2] Rename Doc/usage_guide.md to Doc/HUONG_DAN_SU_DUNG_CHI_TIET.md using `git mv`
- [ ] T023 [P] [US2] Rename Doc/references.md to Doc/TAI_LIEU_THAM_KHAO.md using `git mv`
- [ ] T024 [P] [US2] Rename Doc/singleton_pattern.md to Doc/MAU_THIET_KE_SINGLETON.md using `git mv`

### US2: Update File References

- [ ] T025 [US2] Find all markdown links to renamed files with `grep -r "implementation_guide.md" . --include="*.md"`
- [ ] T026 [US2] Update references in README.md to point to new filenames
- [ ] T027 [US2] Update references in Doc/README.md to point to new filenames
- [ ] T028 [US2] Update references in other Doc/*.md files to point to new filenames
- [ ] T029 [US2] Verify no broken links by checking all markdown files manually or with markdown link checker

**US2 Completion Criteria**:
- ✅ Doc/ files renamed to UPPER_SNAKE_CASE Vietnamese (no diacritics)
- ✅ Standard files (README.md, requirements.txt) keep original names
- ✅ All markdown links updated
- ✅ No broken links (all references work)
- ✅ Git history preserved with `git mv`

---

## Phase 5: User Story 3 - Đọc code với comment tiếng Việt (P3)

**Story Goal**: Sinh viên hiểu code logic qua comments/docstrings tiếng Việt.

**Independent Test Criteria**:
- Mở Python file → Comments/docstrings bằng tiếng Việt
- Code logic không thay đổi
- Python syntax valid (pass `python -m py_compile`)
- Tests vẫn pass

### US3: Localize Source/ Comments

- [ ] T030 [P] [US3] Localize comments and docstrings in Source/singletons/basic_singleton.py following Google Style
- [ ] T031 [P] [US3] Localize comments and docstrings in Source/singletons/metaclass_singleton.py following Google Style
- [ ] T032 [P] [US3] Localize comments and docstrings in Source/singletons/thread_safe_singleton.py following Google Style
- [ ] T033 [P] [US3] Localize comments and docstrings in Source/demos/demo_basic.py following Google Style
- [ ] T034 [P] [US3] Localize comments and docstrings in Source/demos/demo_threading.py following Google Style
- [ ] T035 [P] [US3] Localize comments and docstrings in Source/utils/logger.py following Google Style
- [ ] T036 [P] [US3] Localize __init__.py docstrings in Source/singletons/__init__.py
- [ ] T037 [P] [US3] Localize __init__.py docstrings in Source/demos/__init__.py
- [ ] T038 [P] [US3] Localize __init__.py docstrings in Source/utils/__init__.py

### US3: Localize Executable/ Comments

- [ ] T039 [P] [US3] Localize comments and docstrings in Executable/run_all_demos.py
- [ ] T040 [P] [US3] Localize comments and docstrings in Executable/run_basic_demo.py
- [ ] T041 [P] [US3] Localize comments and docstrings in Executable/run_threading_demo.py

### US3: Localize tests/ Comments

- [ ] T042 [P] [US3] Localize comments and docstrings in tests/__init__.py if any exist
- [ ] T043 [P] [US3] Localize comments in any test files in tests/ directory

### US3: Validation

- [ ] T044 [US3] Run `python -m py_compile` on all .py files to verify syntax validity
- [ ] T045 [US3] Run `pytest tests/` to verify all tests still pass
- [ ] T046 [US3] Run demo scripts: `python Executable/run_basic_demo.py`
- [ ] T047 [US3] Run demo scripts: `python Executable/run_threading_demo.py`
- [ ] T048 [US3] Run demo scripts: `python Executable/run_all_demos.py`
- [ ] T049 [US3] Manual review: Open 3 random .py files, verify docstrings are Vietnamese and follow Google Style

**US3 Completion Criteria**:
- ✅ 100% Python files have Vietnamese comments/docstrings
- ✅ Code logic unchanged (variable/function names still English)
- ✅ Python syntax valid (py_compile passes)
- ✅ All tests pass
- ✅ Demo scripts run successfully
- ✅ Google Style docstrings format maintained

---

## Phase 6: Final Validation & Polish

**Goal**: Comprehensive validation và final touches.

### Cross-Story Validation

- [ ] T050 Run full encoding check: `find . -name "*.md" -o -name "*.py" -exec file -i {} \;` and verify all UTF-8
- [ ] T051 Run pytest full test suite with `pytest tests/ -v`
- [ ] T052 Verify markdown rendering in VS Code preview for all .md files
- [ ] T053 Check for any remaining English content that should be Vietnamese (except technical terms)
- [ ] T054 Verify consistency of technical terms across all files (use grep to check variations)

### Git & Documentation

- [ ] T055 Create comprehensive git commit: `git add . && git commit -m "Việt hóa codebase: tài liệu, file names, comments"`
- [ ] T056 Update CLAUDE.md if needed with localization notes at `/home/thanh/bao_cao_mau_thiet_ke/CLAUDE.md`
- [ ] T057 Generate final validation report in `specs/003-vietnamese-codebase-localization/VALIDATION_REPORT.md`

### User Feedback

- [ ] T058 (Optional) Share with 2-3 Vietnamese students for feedback
- [ ] T059 (Optional) Iterate based on feedback if issues found

**Phase 6 Completion Criteria**:
- ✅ All validation checks pass
- ✅ Git history clean and organized
- ✅ Validation report documents success
- ✅ (Optional) User feedback positive

---

## Dependencies & Execution Order

### Story Dependencies

```mermaid
graph TD
    Setup[Phase 1: Setup] --> Found[Phase 2: Foundational]
    Found --> US1[Phase 3: US1 - Documents]
    US1 --> US2[Phase 4: US2 - Rename]
    US2 --> US3[Phase 5: US3 - Code Comments]
    US3 --> Final[Phase 6: Final Validation]

    style US1 fill:#90EE90
    style US2 fill:#87CEEB
    style US3 fill:#DDA0DD
```

**Critical Path**:
1. Phase 1 (Setup) MUST complete first
2. Phase 2 (Foundational) MUST complete before user stories
3. US1 MUST complete before US2 (references depend on localized content)
4. US2 should complete before US3 (cleaner to rename then localize comments)
5. Phase 6 runs after all user stories

**Parallel Opportunities**:
- Within Phase 1: T001, T002, T005 can run parallel
- Within Phase 2: T006, T007, T008 can run parallel
- Within US1: T010-T017 (all [P]) can run parallel
- Within US2: T021-T024 (all [P]) can run parallel
- Within US3: T030-T043 (all [P]) can run parallel

---

## Parallel Execution Examples

### Maximum Parallelism (US1 - Document Localization)

```bash
# Start all document localization tasks in parallel
# Terminal 1
vim README.md  # T010

# Terminal 2
vim HUONG_DAN_SU_DUNG.md  # T011

# Terminal 3
vim Doc/implementation_guide.md  # T014

# Terminal 4
vim Doc/usage_guide.md  # T015

# Terminal 5
vim Doc/references.md  # T016
```

**Rationale**: All [P] tasks operate on different files with no dependencies.

### Maximum Parallelism (US3 - Code Comments)

```bash
# Localize Source/ files in parallel
# Terminal 1
vim Source/singletons/basic_singleton.py  # T030

# Terminal 2
vim Source/singletons/metaclass_singleton.py  # T031

# Terminal 3
vim Source/demos/demo_basic.py  # T033

# Terminal 4
vim Executable/run_all_demos.py  # T039
```

**Rationale**: Each Python file independent, can localize simultaneously.

---

## Task Checklist Summary

### By Phase
- **Phase 1 (Setup)**: 5 tasks
- **Phase 2 (Foundational)**: 4 tasks
- **Phase 3 (US1 - P1)**: 11 tasks
- **Phase 4 (US2 - P2)**: 9 tasks
- **Phase 5 (US3 - P3)**: 20 tasks
- **Phase 6 (Final)**: 10 tasks

### By Type
- **Parallelizable [P]**: 38 tasks
- **Sequential**: 21 tasks
- **Total**: 59 tasks

### By Story
- **US1 (P1)**: 11 tasks → MVP delivery
- **US2 (P2)**: 9 tasks → Enhanced navigation
- **US3 (P3)**: 20 tasks → Full learning experience

---

## Success Metrics

Track progress against success criteria from spec.md:

- [ ] **SC-001**: Sinh viên đọc tài liệu không cần dịch thuật (achieved after US1)
- [ ] **SC-002**: Sinh viên tìm file nhanh hơn 50% (achieved after US2)
- [ ] **SC-003**: 100% markdown bằng tiếng Việt (achieved after US1)
- [ ] **SC-004**: 100% comments/docstrings bằng tiếng Việt (achieved after US3)
- [ ] **SC-005**: Không có lỗi encoding (verified in Phase 6)
- [ ] **SC-006**: References hoạt động (verified after US2 and Phase 6)
- [ ] **SC-007**: 90% sinh viên feedback positive (optional user testing)

---

## Notes

**MVP = User Story 1 Only**:
- Delivers core value: Vietnamese documentation
- Can be deployed independently
- Estimated: 3-4 hours
- Students can read and learn immediately

**Full Feature (US1 + US2 + US3)**:
- Complete localization experience
- Estimated: 6-8 hours
- Maximum value for Vietnamese students

**Technical Constraints**:
- UTF-8 encoding mandatory
- Technical terms keep English (consistency critical)
- Python syntax must validate (py_compile)
- Git history preserved (use git mv)
- Tests must pass (pytest)

**Quality Gates**:
- After US1: Markdown validation + encoding check
- After US2: Link validation + navigation test
- After US3: Python syntax + pytest + demo runs
- Phase 6: Comprehensive cross-validation
