# Quick Start Guide: Singleton Pattern Demonstration

**Project**: Singleton Pattern Demonstration
**Target Audience**: Students, developers learning design patterns
**Time to Complete**: 15-30 minutes
**Prerequisites**: Python 3.8+ installed

## What You'll Learn

- What the Singleton design pattern is and why it's used
- How to implement Singleton in Python (3 different approaches)
- Thread-safety considerations for singleton implementations
- Real-world applications: database connections and configuration management
- Common pitfalls and how to avoid them

## Installation

### 1. Clone/Download the Project

```bash
git clone <repository-url>
cd bao_cao_mau_thiet_ke
```

### 2. Verify Python Version

```bash
python --version
# Should show Python 3.8 or higher
```

### 3. Install Optional Dependencies (for testing)

```bash
pip install -r requirements.txt
```

**Note**: Core demonstrations work with Python standard library only. Optional dependencies are only for running tests and generating diagrams.

## Quick Start (5 Minutes)

### Run All Demonstrations

```bash
cd Executable
python run_all_demos.py
```

This will run all demonstrations in sequence:
1. Basic Singleton Pattern
2. Thread-Safe Singleton
3. Database Manager Example

### Expected Output

You should see clearly formatted output showing:
- Singleton instance creation
- Proof that multiple calls return same instance
- Thread-safety demonstrations
- Database connection pooling
- Configuration caching

## Project Structure Overview

```
.
├── Source/              # Core singleton implementations
│   ├── singletons/      # Pattern implementations
│   └── demos/           # Demonstration modules
├── Executable/          # Runnable demo scripts (START HERE)
├── Database/            # Database files and scripts
├── Doc/                 # Comprehensive documentation
└── tests/               # Testing examples
```

## Step-by-Step Learning Path

### Level 1: Understanding the Pattern (10 minutes)

1. **Read the theory**:
   ```bash
   # Open in your text editor or viewer
   Doc/singleton_pattern.md
   ```
   This explains WHAT Singleton is and WHY you'd use it.

2. **Run basic demonstration**:
   ```bash
   cd Executable
   python run_basic_demo.py
   ```
   Watch how multiple attempts to create instances return the same object.

3. **Examine basic implementation**:
   ```bash
   # Open in your editor
   Source/singletons/basic_singleton.py
   ```
   See how it's implemented with comments explaining each part.

### Level 2: Thread Safety (10 minutes)

4. **Run threading demonstration**:
   ```bash
   cd Executable
   python run_threading_demo.py
   ```
   See what happens when multiple threads try to access singleton simultaneously.

5. **Compare implementations**:
   - Basic singleton: `Source/singletons/basic_singleton.py`
   - Thread-safe singleton: `Source/singletons/thread_safe_singleton.py`

   Notice the difference: locks and double-checked locking pattern.

6. **Read about thread safety**:
   ```bash
   Doc/implementation_guide.md  # Section on thread-safety
   ```

### Level 3: Real-World Applications (10 minutes)

7. **Run database demonstration**:
   ```bash
   cd Executable
   python run_database_demo.py
   ```
   See singleton pattern applied to database connection management.

8. **Examine practical examples**:
   - Database Manager: `Source/singletons/database_manager.py`
   - Config Manager: `Source/singletons/config_manager.py`

9. **Review usage guide**:
   ```bash
   Doc/usage_guide.md
   ```
   Learn when to use (and NOT use) singleton pattern.

## Common Commands

### Run Individual Demonstrations

```bash
# Basic singleton behavior
python Executable/run_basic_demo.py

# Thread-safety demonstration
python Executable/run_threading_demo.py

# Database integration
python Executable/run_database_demo.py

# All demonstrations
python Executable/run_all_demos.py
```

### Initialize Database

```bash
# Create and populate database
cd Database/scripts
python create_schema.py
python populate_data.py
```

### Run Tests

```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_basic_singleton.py

# Run with verbose output
pytest -v tests/
```

### View Documentation

All documentation is in Markdown format in the `Doc/` directory:

```bash
Doc/README.md                   # Project overview
Doc/singleton_pattern.md        # Pattern theory
Doc/implementation_guide.md     # Implementation details
Doc/usage_guide.md              # Usage guidelines
Doc/diagrams/                   # UML diagrams
```

## What to Observe

### In Basic Demo:
- ✓ Multiple variable assignments point to same instance
- ✓ Instance ID (`id(obj)`) is identical across references
- ✓ Changes to state are visible everywhere

### In Threading Demo:
- ✓ All threads receive same instance (same ID)
- ✓ No duplicate instances created despite concurrent access
- ✓ Thread-safe version has no race conditions

### In Database Demo:
- ✓ Single database connection serves entire application
- ✓ Multiple components use same connection manager
- ✓ Configuration loaded once and cached

## Troubleshooting

### Python Version Issues

**Problem**: Script fails with syntax errors
**Solution**: Ensure Python 3.8+:
```bash
python --version
# or try
python3 --version
```

### Module Import Errors

**Problem**: `ModuleNotFoundError: No module named 'Source'`
**Solution**: Run scripts from project root or add to PYTHONPATH:
```bash
# From project root
cd /path/to/bao_cao_mau_thiet_ke
python Executable/run_basic_demo.py

# Or set PYTHONPATH
export PYTHONPATH=/path/to/bao_cao_mau_thiet_ke:$PYTHONPATH
```

### Database Not Found

**Problem**: `sqlite3.OperationalError: unable to open database file`
**Solution**: Initialize database:
```bash
cd Database/scripts
python create_schema.py
```

### Tests Fail

**Problem**: pytest not found
**Solution**: Install test dependencies:
```bash
pip install pytest pytest-xdist
```

## Next Steps

After completing the quick start:

1. **Modify the code**: Try changing implementations to see what breaks
2. **Add your own singleton**: Create a new singleton class following the patterns
3. **Read advanced topics**: Dive into `Doc/implementation_guide.md`
4. **Study the tests**: See how to test singleton patterns in `tests/`
5. **Review anti-patterns**: Learn what NOT to do in `Doc/singleton_pattern.md`

## Learning Exercises

Try these hands-on exercises:

### Exercise 1: Break Thread-Safety
1. Open `Source/singletons/thread_safe_singleton.py`
2. Comment out the lock mechanism
3. Run `python Executable/run_threading_demo.py`
4. Observe what happens (spoiler: race conditions!)

### Exercise 2: Create Logger Singleton
1. Create `Source/singletons/logger_singleton.py`
2. Implement a thread-safe logger using singleton pattern
3. Use it in a demo script
4. Compare with `Source/utils/logger.py`

### Exercise 3: Test Singleton
1. Open `tests/test_basic_singleton.py`
2. Add a test that verifies only one instance exists
3. Run with pytest
4. Try to make it fail (then fix it)

## Key Takeaways

After completing this quick start, you should understand:

✓ **Pattern Purpose**: Singleton ensures only one instance of a class exists
✓ **Use Cases**: Database connections, configuration, logging, caching
✓ **Thread Safety**: Locks needed for multi-threaded environments
✓ **Trade-offs**: Global state vs. convenience vs. testing difficulty
✓ **Python Approaches**: `__new__`, metaclasses, module-level variables

## Additional Resources

- **Full Documentation**: See `Doc/` directory for comprehensive guides
- **UML Diagrams**: Visual representations in `Doc/diagrams/`
- **Code Comments**: All source files heavily commented
- **Test Examples**: See `tests/` for testing strategies

## Questions or Issues?

- Review `Doc/singleton_pattern.md` for pattern theory
- Check `Doc/implementation_guide.md` for implementation details
- Read `Doc/usage_guide.md` for best practices
- Examine code comments in `Source/singletons/`

## Success Criteria

You've successfully completed the quick start when you can:

1. ✓ Explain what Singleton pattern is in your own words
2. ✓ Identify when to use (and not use) Singleton
3. ✓ Implement a basic singleton in Python
4. ✓ Explain why thread-safety matters for singletons
5. ✓ Run all demonstrations and understand the output
6. ✓ Describe at least two real-world use cases for Singleton

---

**Estimated Time**: 15-30 minutes
**Next**: Read `Doc/singleton_pattern.md` for deeper understanding
**Status**: Ready to start learning!
