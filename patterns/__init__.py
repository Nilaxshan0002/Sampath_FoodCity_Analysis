# Patterns package
# This file serves as the main initialization module for the patterns package

# Import design pattern managers from their respective modules
from .strategy import StrategyManager      # Manager for Strategy pattern implementations
from .facade import FacadeManager          # Manager for Facade pattern implementations
from .singleton import SingletonManager    # Manager for Singleton pattern implementations
from .factory import FactoryManager        # Manager for Factory pattern implementations
from .observer import ObserverManager      # Manager for Observer pattern implementations

# __all__ defines the public interface of this package
# It specifies which symbols are exported when someone uses "from patterns import *"
__all__ = [
    'StrategyManager',    # Export StrategyManager for strategy pattern operations
    'FacadeManager',      # Export FacadeManager for facade pattern operations
    'SingletonManager',   # Export SingletonManager for singleton pattern operations
    'FactoryManager',     # Export FactoryManager for factory pattern operations
    'ObserverManager'     # Export ObserverManager for observer pattern operations
]