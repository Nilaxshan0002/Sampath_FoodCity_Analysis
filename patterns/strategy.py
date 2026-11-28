"""
Strategy Pattern Implementation
This module provides a flexible Strategy pattern for registering and executing different strategies
"""

from typing import Dict, Any, Callable

class StrategyManager:
    """
    Manage and execute strategies
    Provides a registry for named strategies and executes them by name
    """
    
    def __init__(self):
        """Initialize the StrategyManager with an empty strategy registry"""
        self._strategies = {}  # Dictionary to store strategies (name -> callable)
    
    def register(self, name: str, strategy: Callable):
        """
        Register a strategy with a given name
        
        Args:
            name: Unique name/key to identify the strategy
            strategy: Callable function/class that implements the strategy
        """
        self._strategies[name] = strategy  # Store the strategy in the registry
    
    def execute(self, name: str, *args, **kwargs) -> Any:
        """
        Execute a strategy by name with the provided arguments
        
        Args:
            name: Name of the strategy to execute
            *args: Positional arguments to pass to the strategy
            **kwargs: Keyword arguments to pass to the strategy
            
        Returns:
            Result of the strategy execution
            
        Raises:
            ValueError: If the strategy name is not found in the registry
        """
        # Check if strategy exists in registry
        if name not in self._strategies:
            raise ValueError(f"Strategy not found: {name}")
        
        # Execute the strategy with the provided arguments
        return self._strategies[name](*args, **kwargs)
    
    def get_all(self) -> list:
        """
        Get all registered strategy names
        
        Returns:
            List of all strategy names currently registered
        """
        return list(self._strategies.keys())  # Return all registered strategy names