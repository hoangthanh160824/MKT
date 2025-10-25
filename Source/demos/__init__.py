"""
Demonstration Modules

This package contains demonstration modules that showcase singleton behavior.

Modules:
- demo_basic: Basic singleton behavior demonstrations
- demo_threading: Thread-safety demonstrations
"""

from .demo_basic import (
    demonstrate_instance_identity,
    demonstrate_state_sharing,
    demonstrate_thread_safe_comparison,
    run_all_basic_demos
)

from .demo_threading import (
    demonstrate_thread_safe_access,
    demonstrate_concurrent_state_access,
    demonstrate_performance_impact,
    run_all_threading_demos
)

__all__ = [
    # Basic demos
    'demonstrate_instance_identity',
    'demonstrate_state_sharing',
    'demonstrate_thread_safe_comparison',
    'run_all_basic_demos',
    # Threading demos
    'demonstrate_thread_safe_access',
    'demonstrate_concurrent_state_access',
    'demonstrate_performance_impact',
    'run_all_threading_demos',
]
