"""
Decorators for common functionality
This module provides reusable decorators for cross-cutting concerns like timing, logging, retries, caching, and validation
"""

import time
import functools
from typing import Any, Callable, Optional
from datetime import datetime
import logging

# Setup logging for the module
logger = logging.getLogger(__name__)


def timer(func: Callable) -> Callable:
    """
    Decorator to measure function execution time and print the duration
    
    Args:
        func: Function to decorate
        
    Returns:
        Wrapped function that measures and reports execution time
    """
    @functools.wraps(func)  # Preserve function metadata (name, docstring, etc.)
    def wrapper(*args, **kwargs):
        # Record start time
        start_time = time.time()
        
        # Execute the original function
        result = func(*args, **kwargs)
        
        # Calculate and print execution time
        end_time = time.time()
        duration = end_time - start_time
        
        print(f"⏱️ {func.__name__} took {duration:.4f}s")
        
        return result
    return wrapper


def log_function_call(func: Callable) -> Callable:
    """
    Decorator to log function calls with timestamp and parameters
    
    Args:
        func: Function to decorate
        
    Returns:
        Wrapped function that logs calls and results
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Get current timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Format arguments for logging (skip 'self' parameter)
        args_str = ", ".join(str(a) for a in args[1:])  # Skip self
        kwargs_str = ", ".join(f"{k}={v}" for k, v in kwargs.items())
        params = ", ".join(filter(None, [args_str, kwargs_str]))
        
        # Log function call
        print(f"📝 [{timestamp}] Calling {func.__name__}({params})")
        
        try:
            # Execute the original function
            result = func(*args, **kwargs)
            
            # Log successful completion
            print(f"✅ [{timestamp}] {func.__name__} completed successfully")
            return result
        except Exception as e:
            # Log failure
            print(f"❌ [{timestamp}] {func.__name__} failed: {e}")
            raise  # Re-raise the exception
    
    return wrapper


def retry_on_failure(max_attempts: int = 3, delay: float = 1.0) -> Callable:
    """
    Decorator to retry function on failure with specified attempts and delay
    
    Args:
        max_attempts: Maximum number of attempts (default: 3)
        delay: Delay between attempts in seconds (default: 1.0)
        
    Returns:
        Decorated function with retry logic
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            
            # Attempt execution up to max_attempts times
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    # If not the last attempt, wait and retry
                    if attempt < max_attempts - 1:
                        print(f"🔄 Retry {attempt + 1}/{max_attempts} after {delay}s")
                        time.sleep(delay)
            
            # If all attempts fail, raise the last exception
            raise last_exception
        
        return wrapper
    return decorator


def validate_input(validator: Callable) -> Callable:
    """
    Decorator to validate function input using a validator function
    
    Args:
        validator: Validation function that returns True/False
        
    Returns:
        Decorated function with input validation
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Validate inputs using the provided validator
            if not validator(*args, **kwargs):
                raise ValueError(f"Input validation failed for {func.__name__}")
            # Execute the function if validation passes
            return func(*args, **kwargs)
        
        return wrapper
    return decorator


def singleton(cls: type) -> type:
    """
    Decorator to make a class a singleton (only one instance allowed)
    
    Args:
        cls: Class to decorate
        
    Returns:
        Singleton class wrapper
    """
    instances = {}  # Dictionary to store singleton instances
    
    @functools.wraps(cls)
    def wrapper(*args, **kwargs):
        # If instance doesn't exist, create it
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        # Return the existing instance
        return instances[cls]
    
    return wrapper


def cache_result(expiry_seconds: Optional[float] = None) -> Callable:
    """
    Decorator to cache function results with optional expiry
    
    Args:
        expiry_seconds: Cache expiry time in seconds (default: None - no expiry)
        
    Returns:
        Decorated function with caching
    """
    cache = {}  # Dictionary to store cached results
    
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Create cache key from arguments
            key = (args, tuple(sorted(kwargs.items())))
            
            # Check if result is in cache and not expired
            if key in cache:
                result, timestamp = cache[key]
                # Check expiry if set
                if expiry_seconds is None or (time.time() - timestamp) < expiry_seconds:
                    print(f"💾 Cache hit for {func.__name__}")
                    return result
            
            # Execute function and cache result
            result = func(*args, **kwargs)
            cache[key] = (result, time.time())  # Store result with timestamp
            
            return result
        
        return wrapper
    return decorator


def deprecated(func: Callable) -> Callable:
    """
    Decorator to mark a function as deprecated with a warning
    
    Args:
        func: Function to decorate
        
    Returns:
        Wrapped function that shows deprecation warning
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Print deprecation warning
        print(f"⚠️ Warning: {func.__name__} is deprecated and will be removed in future versions")
        # Execute the function
        return func(*args, **kwargs)
    
    return wrapper


def requires_data(func: Callable) -> Callable:
    """
    Decorator to ensure data is loaded before function execution
    Checks for '_data' attribute on the instance
    
    Args:
        func: Function to decorate
        
    Returns:
        Wrapped function that checks for loaded data
    """
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        # Check if data is loaded (requires '_data' attribute)
        if not hasattr(self, '_data') or self._data is None:
            raise ValueError("Data must be loaded before calling this method")
        # Execute the function
        return func(self, *args, **kwargs)
    
    return wrapper


def requires_analysis(func: Callable) -> Callable:
    """
    Decorator to ensure analysis is complete before function execution
    Checks for '_results' attribute on the instance
    
    Args:
        func: Function to decorate
        
    Returns:
        Wrapped function that checks for completed analysis
    """
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        # Check if analysis is complete (requires '_results' attribute)
        if not hasattr(self, '_results') or not self._results:
            raise ValueError("Analysis must be performed before calling this method")
        # Execute the function
        return func(self, *args, **kwargs)
    
    return wrapper


def handle_exceptions(exception_handler: Optional[Callable] = None) -> Callable:
    """
    Decorator to handle exceptions with a custom handler
    
    Args:
        exception_handler: Function to handle exceptions (default: None - re-raise)
        
    Returns:
        Decorated function with exception handling
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            try:
                # Execute the function
                return func(*args, **kwargs)
            except Exception as e:
                # If handler provided, use it
                if exception_handler:
                    return exception_handler(e, *args, **kwargs)
                else:
                    # Otherwise, print error and re-raise
                    print(f"❌ Exception in {func.__name__}: {e}")
                    raise
        
        return wrapper
    return decorator


def measure_performance(func: Callable) -> Callable:
    """
    Decorator to measure and log performance metrics (time and memory)
    
    Args:
        func: Function to decorate
        
    Returns:
        Wrapped function that reports performance metrics
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Record start time
        start_time = time.perf_counter()
        # start_memory = 0  # Could use memory_profiler package for memory tracking
        
        # Execute the function
        result = func(*args, **kwargs)
        
        # Calculate and print execution time
        end_time = time.perf_counter()
        duration = end_time - start_time
        
        print(f"📊 Performance: {func.__name__} - {duration:.4f}s")
        
        return result
    return wrapper


def print_result(prefix: str = "✅ Result:") -> Callable:
    """
    Decorator to print function result with a custom prefix
    
    Args:
        prefix: Prefix for print message (default: "✅ Result:")
        
    Returns:
        Decorated function that prints its result
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Execute the function
            result = func(*args, **kwargs)
            # Print the result with prefix
            print(f"{prefix} {result}")
            return result
        
        return wrapper
    return decorator