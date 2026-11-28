"""
Helper functions - Reusable utility functions
This module provides a collection of reusable utility functions for common operations
"""

from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional, Union
import os
from pathlib import Path


def format_currency(amount: float, symbol: str = "$") -> str:
    """
    Format amount as currency with proper comma separation and decimal places
    
    Args:
        amount: Amount to format (float)
        symbol: Currency symbol (default: $)
        
    Returns:
        Formatted currency string (e.g., "$1,234.56")
    """
    return f"{symbol}{amount:,.2f}"


def format_date(date: Union[datetime, str], format_str: str = "%Y-%m-%d %H:%M:%S") -> str:
    """
    Format date as string using specified format
    
    Args:
        date: Date to format (datetime object or ISO format string)
        format_str: Format string for strftime (default: "%Y-%m-%d %H:%M:%S")
        
    Returns:
        Formatted date string
    """
    # If date is a string, try to parse it
    if isinstance(date, str):
        try:
            date = datetime.fromisoformat(date)
        except ValueError:
            return date
    
    # If date is a datetime object, format it
    if isinstance(date, datetime):
        return date.strftime(format_str)
    
    # Fallback: return string representation
    return str(date)


def get_timestamp() -> str:
    """
    Get current timestamp as a string formatted for filenames
    
    Returns:
        Current timestamp string (e.g., "20240115_143022")
    """
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def safe_get(data: Dict, key: str, default: Any = None) -> Any:
    """
    Safely get value from dictionary with dot notation support for nested keys
    
    Args:
        data: Dictionary to get value from
        key: Key or dot-notation path (e.g., 'user.name.address')
        default: Default value if key not found (default: None)
        
    Returns:
        Value from dictionary or default if not found
    """
    # Return default if data or key is empty
    if not data or not key:
        return default
    
    # Split key by dots for nested access
    parts = key.split('.')
    current = data
    
    # Traverse the dictionary using parts
    for part in parts:
        if isinstance(current, dict) and part in current:
            current = current[part]
        else:
            return default
    
    return current


def truncate_string(text: str, max_length: int = 50, suffix: str = "...") -> str:
    """
    Truncate string to maximum length with ellipsis suffix
    
    Args:
        text: Text to truncate
        max_length: Maximum allowed length (default: 50)
        suffix: Suffix to add when truncated (default: "...")
        
    Returns:
        Truncated string with suffix if truncated, original otherwise
    """
    # Return original if text fits within max_length
    if len(text) <= max_length:
        return text
    # Truncate and add suffix
    return text[:max_length - len(suffix)] + suffix


def is_valid_date(date_str: str, format_str: str = "%Y-%m-%d") -> bool:
    """
    Check if a string is a valid date in the specified format
    
    Args:
        date_str: Date string to check
        format_str: Expected date format (default: "%Y-%m-%d")
        
    Returns:
        True if valid date, False otherwise
    """
    try:
        datetime.strptime(date_str, format_str)
        return True
    except ValueError:
        return False


def get_file_size(file_path: Union[str, Path]) -> str:
    """
    Get human-readable file size with appropriate units (B, KB, MB, GB, TB)
    
    Args:
        file_path: Path to file (string or Path object)
        
    Returns:
        Human-readable file size (e.g., "1.5 MB")
    """
    path = Path(file_path)
    # Return "0 B" if file doesn't exist
    if not path.exists():
        return "0 B"
    
    # Get file size in bytes
    size = path.stat().st_size
    
    # Convert to appropriate unit
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size < 1024.0:
            return f"{size:.1f} {unit}"
        size /= 1024.0
    return f"{size:.1f} TB"


def ensure_directory(path: Union[str, Path]) -> Path:
    """
    Ensure directory exists, create it if it doesn't
    
    Args:
        path: Directory path (string or Path object)
        
    Returns:
        Path object of the directory
    """
    path = Path(path)
    # Create directory and all parent directories if needed
    path.mkdir(parents=True, exist_ok=True)
    return path


def clean_filename(filename: str) -> str:
    """
    Clean filename by removing invalid characters for filesystem
    
    Args:
        filename: Original filename
        
    Returns:
        Cleaned filename with invalid characters replaced by underscores
    """
    # Define invalid characters for filenames
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        filename = filename.replace(char, '_')
    # Strip leading/trailing whitespace
    return filename.strip()


def chunk_list(items: List, chunk_size: int) -> List[List]:
    """
    Split a list into chunks of specified size
    
    Args:
        items: List to split into chunks
        chunk_size: Size of each chunk
        
    Returns:
        List of chunks (each chunk is a list)
    """
    # Create chunks using list comprehension with range steps
    return [items[i:i + chunk_size] for i in range(0, len(items), chunk_size)]


def calculate_percentage(part: float, total: float) -> float:
    """
    Calculate percentage of part relative to total
    
    Args:
        part: Part value
        total: Total value
        
    Returns:
        Percentage (0-100) as float
    """
    # Return 0 if total is 0 to avoid division by zero
    if total == 0:
        return 0.0
    return (part / total) * 100


def round_to_nearest(value: float, nearest: float) -> float:
    """
    Round a value to the nearest specified increment
    
    Args:
        value: Value to round
        nearest: Nearest value to round to (e.g., 0.5, 5, 10)
        
    Returns:
        Rounded value
    """
    return round(value / nearest) * nearest


def get_date_range(start_date: datetime, end_date: datetime) -> List[datetime]:
    """
    Get a list of dates between start_date and end_date (inclusive)
    
    Args:
        start_date: Start date (datetime object)
        end_date: End date (datetime object)
        
    Returns:
        List of datetime objects for each day in the range
    """
    dates = []
    current = start_date
    # Iterate through each day until end_date
    while current <= end_date:
        dates.append(current)
        current += timedelta(days=1)
    return dates


def format_duration(seconds: float) -> str:
    """
    Format duration in human-readable format with appropriate units
    
    Args:
        seconds: Duration in seconds (float)
        
    Returns:
        Human-readable duration (e.g., "2.5s", "3.0m", "1.5h", "2.0d")
    """
    if seconds < 60:
        return f"{seconds:.1f}s"
    elif seconds < 3600:
        minutes = seconds / 60
        return f"{minutes:.1f}m"
    elif seconds < 86400:
        hours = seconds / 3600
        return f"{hours:.1f}h"
    else:
        days = seconds / 86400
        return f"{days:.1f}d"


def convert_to_dict(obj: Any, exclude: List[str] = None) -> Dict:
    """
    Convert an object to dictionary using its __dict__ attribute
    
    Args:
        obj: Object to convert
        exclude: List of attribute names to exclude (default: None)
        
    Returns:
        Dictionary representation of the object
    """
    # Check if object has __dict__ attribute
    if hasattr(obj, '__dict__'):
        result = obj.__dict__.copy()
        # Remove excluded keys if specified
        if exclude:
            for key in exclude:
                result.pop(key, None)
        return result
    # Return empty dict for objects without __dict__
    return {}


def merge_dicts(dict1: Dict, dict2: Dict) -> Dict:
    """
    Deep merge two dictionaries recursively
    
    Args:
        dict1: First dictionary
        dict2: Second dictionary (overrides dict1 on conflicts)
        
    Returns:
        Merged dictionary
    """
    # Start with a copy of dict1
    result = dict1.copy()
    
    # Iterate through dict2 items
    for key, value in dict2.items():
        # If both values are dictionaries, merge them recursively
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = merge_dicts(result[key], value)
        else:
            # Otherwise, override with dict2 value
            result[key] = value
    return result


def flatten_dict(d: Dict, parent_key: str = '', sep: str = '.') -> Dict:
    """
    Flatten a nested dictionary using dot notation for keys
    
    Args:
        d: Dictionary to flatten
        parent_key: Parent key prefix (for recursive calls)
        sep: Separator for nested keys (default: '.')
        
    Returns:
        Flattened dictionary with dot-notation keys
    """
    items = []
    for k, v in d.items():
        # Build the new key with parent prefix
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        # If value is a dict, recursively flatten it
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)


def sort_by_key(items: List[Dict], key: str, reverse: bool = False) -> List[Dict]:
    """
    Sort a list of dictionaries by a specific key
    
    Args:
        items: List of dictionaries to sort
        key: Key to sort by
        reverse: Sort in reverse order (default: False)
        
    Returns:
        Sorted list of dictionaries
    """
    return sorted(items, key=lambda x: x.get(key, 0), reverse=reverse)


def group_by_key(items: List[Dict], key: str) -> Dict:
    """
    Group a list of dictionaries by a specific key
    
    Args:
        items: List of dictionaries to group
        key: Key to group by
        
    Returns:
        Dictionary with group keys and lists of items
    """
    result = {}
    for item in items:
        # Get the group key from the item
        group_key = item.get(key)
        # Initialize list if key doesn't exist
        if group_key not in result:
            result[group_key] = []
        # Append item to the group
        result[group_key].append(item)
    return result


def count_occurrences(items: List, case_sensitive: bool = True) -> Dict:
    """
    Count occurrences of items in a list
    
    Args:
        items: List of items to count
        case_sensitive: Whether to be case-sensitive (default: True)
        
    Returns:
        Dictionary with item counts
    """
    # Convert to lowercase if case-insensitive
    if not case_sensitive:
        items = [str(item).lower() for item in items]
    
    # Count occurrences
    result = {}
    for item in items:
        result[item] = result.get(item, 0) + 1
    return result


def get_unique_values(items: List, case_sensitive: bool = True) -> List:
    """
    Get unique values from a list
    
    Args:
        items: List of items
        case_sensitive: Whether to be case-sensitive (default: True)
        
    Returns:
        List of unique values
    """
    # Convert to lowercase if case-insensitive
    if not case_sensitive:
        items = [str(item).lower() for item in items]
    # Return unique values as a list
    return list(set(items))


def filter_by_condition(items: List, condition: callable) -> List:
    """
    Filter items by a condition function
    
    Args:
        items: List of items to filter
        condition: Filter function that returns True/False
        
    Returns:
        Filtered list containing only items that pass the condition
    """
    return [item for item in items if condition(item)]


def map_values(items: List, mapper: callable) -> List:
    """
    Apply a mapping function to each item in a list
    
    Args:
        items: List of items
        mapper: Mapping function
        
    Returns:
        Mapped list with transformed items
    """
    return [mapper(item) for item in items]


def reduce_values(items: List, reducer: callable, initial: Any = None) -> Any:
    """
    Reduce a list of items using a reducer function
    
    Args:
        items: List of items to reduce
        reducer: Reduction function (takes accumulator and item)
        initial: Initial value for accumulator (default: None)
        
    Returns:
        Reduced value
    """
    # If initial value is provided, start with it
    if initial is not None:
        result = initial
        for item in items:
            result = reducer(result, item)
        return result
    # If items is not empty, start with first item
    elif items:
        result = items[0]
        for item in items[1:]:
            result = reducer(result, item)
        return result
    # Return None for empty list with no initial
    return None