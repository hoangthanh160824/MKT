"""
Utility Modules

This package contains utility modules used across the project.

Utilities:
- logger: Module-level singleton logger demonstrating Python's natural singleton pattern
"""

from .logger import logger, LogLevel, ModuleLogger

__all__ = [
    'logger',
    'LogLevel',
    'ModuleLogger',
]
