"""
Unit tests for data loader
This module contains unit tests for the DataLoader class functionality
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
import pandas as pd
from pathlib import Path
from data.data_loader import DataLoader


class TestDataLoader(unittest.TestCase):
    """Test DataLoader class methods and functionality"""
    
    def setUp(self):
        """Setup test data before each test method runs"""
        # Define the path to the test CSV file
        self.test_file = "data/supermarket_sales.csv"
        
        # Create a DataLoader instance for testing
        self.loader = DataLoader(self.test_file)
    
    def test_load_data(self):
        """
        Test loading data from CSV file
        Verifies that data is loaded successfully and is non-empty
        """
        # Load data using the DataLoader
        data = self.loader.load()
        
        # Assert that data is not None
        self.assertIsNotNone(data)
        
        # Assert that data has at least one record
        self.assertTrue(len(data) > 0)
    
    def test_get_metadata(self):
        """
        Test getting metadata from loaded data
        Verifies that metadata contains expected keys
        """
        # First load the data to populate metadata
        self.loader.load()
        
        # Get metadata from the loader
        metadata = self.loader.get_metadata()
        
        # Assert that metadata contains file name
        self.assertIn('file_name', metadata)
        
        # Assert that metadata contains record count
        self.assertIn('record_count', metadata)
    
    def test_get_summary(self):
        """
        Test getting summary statistics from loaded data
        Verifies that summary contains expected keys
        """
        # First load the data to populate summary
        self.loader.load()
        
        # Get summary from the loader
        summary = self.loader.get_summary()
        
        # Assert that summary contains total records
        self.assertIn('total_records', summary)
        
        # Assert that summary contains regions
        self.assertIn('regions', summary)
    
    def test_load_data_file_not_found(self):
        """
        Test loading data from non-existent file
        Verifies that FileNotFoundError is raised
        """
        # Create a loader with non-existent file
        loader = DataLoader("nonexistent_file.csv")
        
        # Assert that FileNotFoundError is raised
        with self.assertRaises(FileNotFoundError):
            loader.load()


if __name__ == "__main__":
    unittest.main()