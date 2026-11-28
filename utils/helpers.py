"""
Helper functions
This module provides basic utility functions for common operations used throughout the application
"""

from datetime import datetime
from typing import Dict, Any

def format_currency(amount: float) -> str:
    """
    Format amount as currency with comma separators and 2 decimal places
    
    Args:
        amount: Amount to format (float)
        
    Returns:
        Formatted currency string (e.g., "$1,234.56")
    """
    return f"${amount:,.2f}"


def format_date(date: datetime) -> str:
    """
    Format date as string in standard format
    
    Args:
        date: Date to format (datetime object)
        
    Returns:
        Formatted date string (e.g., "2024-01-15 14:30:22")
    """
    return date.strftime("%Y-%m-%d %H:%M:%S")


def get_timestamp() -> str:
    """
    Get current timestamp as a string formatted for filenames
    
    Returns:
        Current timestamp string (e.g., "20240115_143022")
    """
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def safe_get(data: Dict, key: str, default: Any = None) -> Any:
    """
    Safely get value from dictionary with a default fallback
    
    Args:
        data: Dictionary to get value from
        key: Key to look up
        default: Default value if key not found (default: None)
        
    Returns:
        Value from dictionary or default if key doesn't exist
    """
    return data.get(key, default)