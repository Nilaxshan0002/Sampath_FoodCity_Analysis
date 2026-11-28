# Data package
# This file serves as the main initialization module for the data package

# Import core data handling classes from their respective modules
from .data_loader import DataLoader          # Class for loading data from various sources
from .data_cleaner import DataCleaner        # Class for cleaning and preprocessing data
from .data_validator import DataValidator    # Class for validating data quality and structure

# __all__ defines the public interface of this package
# It specifies which symbols are exported when someone uses "from data import *"
__all__ = [
    'DataLoader',      # Export DataLoader class for loading data files
    'DataCleaner',     # Export DataCleaner class for cleaning operations
    'DataValidator'    # Export DataValidator class for validation checks
]