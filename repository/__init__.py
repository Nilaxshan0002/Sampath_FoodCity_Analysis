# Repository package
# This file serves as the main initialization module for the repository package

# Import the main repository class from its module
from .sales_repository import SalesRepository   # SalesRepository class for data access and persistence

# __all__ defines the public interface of this package
# It specifies which symbols are exported when someone uses "from repository import *"
__all__ = [
    'SalesRepository'   # Export SalesRepository class for data repository operations
]