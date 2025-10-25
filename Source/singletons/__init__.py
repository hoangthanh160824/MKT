"""
Singleton Pattern Implementations

This package contains various implementations of the Singleton design pattern,
demonstrating different approaches and use cases.

Implementations:
- BasicSingleton: Classic singleton using __new__ (NOT thread-safe)
- ThreadSafeSingleton: Production-ready with thread-safety
- MetaclassSingleton: Metaclass-based singleton (reusable)
"""

from .basic_singleton import BasicSingleton, get_basic_singleton
from .thread_safe_singleton import ThreadSafeSingleton, get_thread_safe_singleton
from .metaclass_singleton import (
    MetaclassSingleton,
    ConfigSingleton,
    LoggerSingleton
)

__all__ = [
    'BasicSingleton',
    'get_basic_singleton',
    'ThreadSafeSingleton',
    'get_thread_safe_singleton',
    'MetaclassSingleton',
    'ConfigSingleton',
    'LoggerSingleton',
]
