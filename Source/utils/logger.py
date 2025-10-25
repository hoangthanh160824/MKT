"""
Module-Level Singleton Logger Utility

This module demonstrates the simplest form of singleton in Python:
module-level variables. In Python, modules are naturally singletons
because the import system caches imported modules.

This approach is often preferable to class-based singletons for simple
utilities like logging, configuration, etc.

Pattern:
- Module is loaded once
- Module-level variables are initialized once
- Multiple imports reference the same module
- No need for explicit singleton pattern implementation

Advantages:
- Simplest possible implementation
- Most Pythonic approach
- No thread-safety concerns (module loading is thread-safe)
- Clear and readable

Use when:
- You need simple shared state
- You don't need multiple instances
- You don't need complex initialization logic
"""

import sys
from datetime import datetime
from typing import List, Dict, Any
from enum import Enum


class LogLevel(Enum):
    """Log level enumeration."""
    DEBUG = 1
    INFO = 2
    WARNING = 3
    ERROR = 4
    CRITICAL = 5


class ModuleLogger:
    """
    Simple logger class that will be instantiated once at module level.

    This class itself is not a singleton - the singleton pattern is
    achieved by creating only one instance at module level and exporting it.
    """

    def __init__(self, name: str = "SingletonDemo"):
        """
        Initialize the logger.

        Args:
            name: Name of the logger
        """
        self.name = name
        self.logs: List[Dict[str, Any]] = []
        self.min_level = LogLevel.INFO
        self.created_at = datetime.now()

    def _log(self, level: LogLevel, message: str) -> None:
        """
        Internal logging method.

        Args:
            level: Log level
            message: Log message
        """
        if level.value >= self.min_level.value:
            log_entry = {
                'timestamp': datetime.now(),
                'level': level.name,
                'message': message,
                'logger': self.name
            }
            self.logs.append(log_entry)

            # Also print to stdout for visibility
            timestamp_str = log_entry['timestamp'].strftime('%Y-%m-%d %H:%M:%S')
            print(f"[{timestamp_str}] [{level.name}] {message}")

    def debug(self, message: str) -> None:
        """Log a debug message."""
        self._log(LogLevel.DEBUG, message)

    def info(self, message: str) -> None:
        """Log an info message."""
        self._log(LogLevel.INFO, message)

    def warning(self, message: str) -> None:
        """Log a warning message."""
        self._log(LogLevel.WARNING, message)

    def error(self, message: str) -> None:
        """Log an error message."""
        self._log(LogLevel.ERROR, message)

    def critical(self, message: str) -> None:
        """Log a critical message."""
        self._log(LogLevel.CRITICAL, message)

    def set_level(self, level: LogLevel) -> None:
        """
        Set the minimum log level.

        Args:
            level: Minimum level to log
        """
        self.min_level = level
        self.info(f"Log level set to {level.name}")

    def get_logs(self, level: LogLevel = None) -> List[Dict[str, Any]]:
        """
        Get all logs or logs of a specific level.

        Args:
            level: Optional level filter

        Returns:
            List of log entries
        """
        if level is None:
            return self.logs.copy()
        return [log for log in self.logs if log['level'] == level.name]

    def clear_logs(self) -> None:
        """Clear all logged messages."""
        self.logs.clear()
        self.info("Logs cleared")

    def get_stats(self) -> Dict[str, Any]:
        """
        Get logger statistics.

        Returns:
            Dictionary with logger stats
        """
        level_counts = {}
        for log in self.logs:
            level = log['level']
            level_counts[level] = level_counts.get(level, 0) + 1

        return {
            'name': self.name,
            'total_logs': len(self.logs),
            'level_breakdown': level_counts,
            'min_level': self.min_level.name,
            'created_at': self.created_at.isoformat(),
            'instance_id': id(self)
        }

    def __str__(self) -> str:
        """String representation."""
        return f"ModuleLogger(name={self.name}, logs={len(self.logs)}, id={id(self)})"


# =============================================================================
# MODULE-LEVEL SINGLETON
# =============================================================================

# Create the single logger instance at module level
# This is the singleton! Any file that imports this module will get
# the same instance of this logger.
logger = ModuleLogger("SingletonDemo")

# Export the logger instance and related classes
__all__ = ['logger', 'LogLevel', 'ModuleLogger']


# =============================================================================
# DEMONSTRATION CODE
# =============================================================================

if __name__ == "__main__":
    # Self-test demonstrating module-level singleton
    print("Module-Level Singleton Logger Self-Test")
    print("=" * 50)

    # Test 1: Basic logging
    print("\nTest 1: Basic Logging")
    logger.info("This is an info message")
    logger.warning("This is a warning")
    logger.error("This is an error")

    # Test 2: Log level filtering
    print("\nTest 2: Log Level Filtering")
    logger.set_level(LogLevel.WARNING)
    logger.info("This info won't be logged")
    logger.warning("This warning will be logged")

    # Test 3: Statistics
    print("\nTest 3: Logger Statistics")
    stats = logger.get_stats()
    print(f"Total logs: {stats['total_logs']}")
    print(f"Level breakdown: {stats['level_breakdown']}")
    print(f"Instance ID: {stats['instance_id']}")

    # Test 4: Demonstrate it's truly a singleton
    print("\nTest 4: Singleton Behavior")
    print(f"Logger instance ID: {id(logger)}")

    # Import again (simulated) - in real code this would be:
    # from Source.utils.logger import logger as logger2
    # For testing, we'll just reference it again
    logger2 = logger
    print(f"Second reference ID: {id(logger2)}")
    print(f"Same instance: {id(logger) == id(logger2)}")

    print("\n✓ Module-level singleton working correctly")
    print("\nKey Point: In Python, modules are singletons!")
    print("Multiple imports of this module all get the same 'logger' instance.")
