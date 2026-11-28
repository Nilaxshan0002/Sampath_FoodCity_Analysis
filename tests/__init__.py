"""
Tests package for Sampath Food City Sales Analysis System
Contains unit tests, integration tests, and test utilities
This package provides comprehensive testing for all system components
"""

# Test utilities and test case classes
from .test_data_loader import TestDataLoader      # Test cases for DataLoader class
from .test_analysis import TestAnalysis            # Test cases for Analysis components
from .test_repository import TestSalesRepository   # Test cases for SalesRepository class
from .test_integration import TestIntegration      # Integration test cases


# __all__ defines the public interface of this package 
# It specifies which symbols are exported when someone uses "from tests import *"
__all__ = [
    'TestDataLoader',       # Export TestDataLoader for data loading tests
    'TestAnalysis',         # Export TestAnalysis for analysis tests
    'TestSalesRepository',  # Export TestSalesRepository for repository tests
    'TestIntegration'       # Export TestIntegration for integration tests
]