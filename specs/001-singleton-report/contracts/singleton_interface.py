"""
Singleton Pattern Interface Contracts

This file defines the interface contracts for all singleton implementations
in the demonstration project. These are educational contracts showing what
methods each singleton class should implement.

Note: This is a design specification, not executable code.
"""

from abc import ABC, abstractmethod
from typing import TypeVar, Generic, Optional
from datetime import datetime
import threading

T = TypeVar('T')


class SingletonInterface(ABC, Generic[T]):
    """
    Base interface contract for all singleton implementations.

    All singleton classes in this project should conform to this interface
    to ensure consistent behavior across different implementation approaches.
    """

    # Class-level attributes (shared across all instances)
    _instance: Optional[T] = None
    _lock: threading.Lock = threading.Lock()

    @classmethod
    @abstractmethod
    def get_instance(cls) -> T:
        """
        Get the singleton instance. Creates it if it doesn't exist.

        Returns:
            The singleton instance of this class

        Thread Safety:
            Thread-safe implementations must use locking

        Idempotency:
            Calling multiple times returns the same instance
            id(get_instance()) == id(get_instance()) must be True
        """
        pass

    @classmethod
    def reset_instance(cls) -> None:
        """
        Reset the singleton instance to None.

        WARNING: This method is for testing purposes only.
        Should not be used in production code.

        Thread Safety:
            Must acquire lock before resetting

        Post-condition:
            cls._instance is None
            Next get_instance() call creates new instance
        """
        with cls._lock:
            cls._instance = None

    @abstractmethod
    def get_instance_info(self) -> dict:
        """
        Get information about this singleton instance.

        Returns:
            Dictionary containing:
            - instance_id: int (id of this instance)
            - created_at: datetime (when instance was created)
            - access_count: int (how many times accessed)
            - class_name: str (name of the singleton class)
        """
        pass


class DatabaseManagerInterface(SingletonInterface['DatabaseManager']):
    """
    Interface contract for DatabaseManager singleton.

    Manages database connections ensuring single connection per application.
    """

    @abstractmethod
    def execute_query(self, query: str, params: tuple = ()) -> list[dict]:
        """
        Execute a SELECT query and return results.

        Args:
            query: SQL SELECT statement
            params: Query parameters (for parameterized queries)

        Returns:
            List of dictionaries, each representing a row

        Raises:
            sqlite3.Error: If query execution fails
            ValueError: If query is not a SELECT statement

        Side Effects:
            - Increments query counter
            - Logs query to query_log
            - Records access timestamp

        Example:
            results = db.execute_query(
                "SELECT * FROM users WHERE email = ?",
                ("alice@example.com",)
            )
        """
        pass

    @abstractmethod
    def execute_update(self, query: str, params: tuple = ()) -> int:
        """
        Execute an INSERT, UPDATE, or DELETE query.

        Args:
            query: SQL modification statement
            params: Query parameters

        Returns:
            Number of rows affected

        Raises:
            sqlite3.Error: If query execution fails
            ValueError: If query is a SELECT statement

        Side Effects:
            - Commits transaction
            - Increments query counter
            - Logs query to query_log
        """
        pass

    @abstractmethod
    def close_connection(self) -> None:
        """
        Close the database connection.

        Post-condition:
            Connection is closed
            Subsequent queries will fail until reconnection

        Note:
            Typically called only on application shutdown
        """
        pass

    @abstractmethod
    def get_statistics(self) -> dict:
        """
        Get database access statistics.

        Returns:
            Dictionary containing:
            - total_queries: int
            - total_updates: int
            - connection_time: datetime
            - last_query_time: datetime
            - recent_queries: list[str] (last 10 queries)
        """
        pass


class ConfigManagerInterface(SingletonInterface['ConfigManager']):
    """
    Interface contract for ConfigManager singleton.

    Manages application configuration with caching.
    """

    @abstractmethod
    def load_config(self) -> None:
        """
        Load configuration from source.

        Side Effects:
            - Loads all settings into memory cache
            - Updates load_timestamp
            - Increments load_count

        Raises:
            IOError: If configuration source is unavailable

        Idempotency:
            Safe to call multiple times (will reload config)
        """
        pass

    @abstractmethod
    def get(self, key: str, default=None):
        """
        Get a configuration value.

        Args:
            key: Configuration key
            default: Default value if key not found

        Returns:
            Configuration value or default

        Side Effects:
            Increments access_count for this key

        Example:
            max_threads = config.get('max_threads', 10)
        """
        pass

    @abstractmethod
    def set(self, key: str, value) -> None:
        """
        Set a configuration value (in-memory only).

        Args:
            key: Configuration key
            value: New value

        Note:
            Changes are in-memory only, not persisted

        Side Effects:
            Updates internal cache
            Does NOT update configuration source
        """
        pass

    @abstractmethod
    def get_all(self) -> dict:
        """
        Get all configuration as dictionary.

        Returns:
            Copy of entire configuration dictionary

        Note:
            Returns a copy to prevent external modification
        """
        pass

    @abstractmethod
    def reload(self) -> None:
        """
        Reload configuration from source.

        Side Effects:
            Discards in-memory changes
            Reloads from source
            Updates load_timestamp
        """
        pass


class DemoInterface(ABC):
    """
    Interface contract for demonstration scripts.

    All demo scripts should follow this pattern for consistency.
    """

    @abstractmethod
    def print_header(self, title: str) -> None:
        """
        Print demonstration section header.

        Args:
            title: Section title

        Output Format:
            ========================================
            DEMONSTRATION: {title}
            ========================================
        """
        pass

    @abstractmethod
    def explain_concept(self) -> None:
        """
        Print explanation of what will be demonstrated.

        Should include:
            - What pattern/concept is being shown
            - Why it matters
            - What to observe in the output
        """
        pass

    @abstractmethod
    def run_demonstration(self) -> None:
        """
        Execute the actual demonstration.

        Should include:
            - Clear step-by-step output
            - Annotations explaining what's happening
            - Results with comparisons
        """
        pass

    @abstractmethod
    def summarize_results(self) -> None:
        """
        Print summary and key takeaways.

        Should include:
            - What was proven/shown
            - Key learning points
            - Suggestions for further exploration
        """
        pass

    def run_full_demo(self) -> None:
        """
        Run complete demonstration workflow.

        Default implementation calls methods in order.
        Can be overridden for custom flow.
        """
        self.print_header(self.__class__.__name__)
        self.explain_concept()
        self.run_demonstration()
        self.summarize_results()


# Type Definitions for Common Data Structures

class ThreadAccessRecord:
    """
    Record of singleton access from a thread.

    Attributes:
        thread_id: ID of accessing thread
        timestamp: When access occurred
        instance_id: id() of singleton instance
        operation: What operation was performed
    """
    thread_id: int
    timestamp: datetime
    instance_id: int
    operation: str


class SingletonStatistics:
    """
    Aggregated statistics about singleton usage.

    Attributes:
        total_accesses: Total number of getInstance calls
        unique_threads: Number of unique threads that accessed instance
        first_access: Timestamp of first access
        last_access: Timestamp of most recent access
        instance_id: id() of the singleton instance
        thread_breakdown: Dict mapping thread_id to access count
    """
    total_accesses: int
    unique_threads: int
    first_access: datetime
    last_access: datetime
    instance_id: int
    thread_breakdown: dict[int, int]


# Expected Behaviors (Contract Constraints)

"""
SINGLETON PATTERN INVARIANTS (must always be true):

1. Single Instance:
   - At any point in time, only one instance exists
   - id(instance1) == id(instance2) for all references

2. Consistent State:
   - All references see the same state
   - Changes to singleton state are visible everywhere

3. Thread Safety (for thread-safe implementations):
   - Concurrent get_instance() calls return same instance
   - No race conditions during instance creation
   - No duplicate instances even under contention

4. Lazy Initialization:
   - Instance created on first get_instance() call
   - Not created before it's needed

5. Global Access:
   - Instance accessible from anywhere via get_instance()
   - No need to pass instance as parameter
"""

"""
DEMONSTRATION CONTRACTS:

1. Clear Output:
   - Each demo prints explanatory text
   - Results are clearly labeled
   - Visual separators between sections

2. Self-Contained:
   - Each demo can run independently
   - Doesn't depend on other demos' state
   - Cleans up after itself (if necessary)

3. Educational Value:
   - Shows both correct and incorrect approaches
   - Explains WHY not just WHAT
   - Provides concrete examples

4. Observable Behavior:
   - Demonstrates pattern with visible output
   - Uses print statements to show state
   - Compares instance IDs to prove singleton behavior
"""

"""
DATABASE MANAGER CONTRACTS:

1. Connection Reuse:
   - Single connection for all operations
   - Connection created lazily on first query
   - Connection reused for subsequent queries

2. Query Logging (for demonstration):
   - All queries logged with timestamp
   - Maximum 100 queries in log (ring buffer)
   - Log accessible via get_statistics()

3. Error Handling:
   - Database errors don't crash application
   - Clear error messages for debugging
   - Connection state remains consistent

4. Transaction Management:
   - SELECT queries don't modify data
   - UPDATE queries automatically committed
   - No nested transaction support (simplified)
"""

"""
CONFIGURATION MANAGER CONTRACTS:

1. Load Once:
   - Configuration loaded on first access
   - Cached in memory for performance
   - Not reloaded unless explicitly requested

2. Performance:
   - get() operations are O(1)
   - No database access after initial load
   - Demonstrates caching benefit

3. Consistency:
   - All parts of application see same config
   - In-memory changes not persisted
   - reload() discards in-memory changes

4. Type Safety:
   - Values stored as strings in database
   - Automatic type conversion where possible
   - get() with default provides type hint
"""
