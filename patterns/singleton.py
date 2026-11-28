"""
Singleton Pattern Implementation
This module provides a simple Singleton pattern implementation for managing shared instances
"""

from typing import Dict, Any

class SingletonManager:
    """
    Singleton pattern implementation
    Manages and provides access to singleton instances across the application
    """
    
    _instances = {}  # Class variable to store all singleton instances (name -> instance)
    
    @classmethod
    def get_instance(cls, name: str, create_func: callable) -> Any:
        """
        Get or create a singleton instance
        
        Args:
            name: Unique name/key for the singleton instance
            create_func: Function that creates the instance if it doesn't exist
            
        Returns:
            The singleton instance for the given name
        """
        # Check if instance already exists for this name
        if name not in cls._instances:
            # Create new instance using the provided create function
            cls._instances[name] = create_func()
        
        # Return the existing or newly created instance
        return cls._instances[name]
    
    @classmethod
    def clear(cls):
        """
        Clear all singleton instances
        Useful for testing or resetting application state
        """
        cls._instances = {}  # Reset the instances dictionary