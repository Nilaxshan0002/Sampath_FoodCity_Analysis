"""
Data loader module - Handles loading data from CSV files
This module provides functionality for loading and validating sales data from CSV files
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
from pathlib import Path
from typing import Optional, Dict, Any


class DataLoader:
    """
    Load sales data from CSV files
    Handles file loading, metadata extraction, and data preprocessing
    """
    
    def __init__(self, file_path: str):
        """
        Initialize data loader with file path
        
        Args:
            file_path: Path to CSV file (string or Path object)
        """
        self.file_path = Path(file_path)  # Convert to Path object for easier file operations
        self._data = None                 # Internal storage for loaded data
        self._metadata = {}               # Internal storage for metadata
    
    def load(self) -> pd.DataFrame:
        """
        Load data from CSV file
        Performs file validation, loading, and initial preprocessing
        
        Returns:
            DataFrame containing sales data
            
        Raises:
            FileNotFoundError: If the file doesn't exist
            Exception: For other loading errors
        """
        # Check if file exists
        if not self.file_path.exists():
            raise FileNotFoundError(f"File not found: {self.file_path}")
        
        try:
            # Load CSV file into pandas DataFrame
            self._data = pd.read_csv(self.file_path)
            
            # Clean column names by removing leading/trailing spaces
            self._data.columns = self._data.columns.str.strip()
            
            # Store metadata about the loaded file
            self._metadata = {
                'file_name': self.file_path.name,           # Name of the file
                'file_size': self.file_path.stat().st_size, # File size in bytes
                'record_count': len(self._data),            # Number of records/rows
                'columns': list(self._data.columns)          # List of column names
            }
            
            # Convert date column to datetime format (MM/DD/YYYY)
            if 'Date' in self._data.columns:
                self._data['Date'] = pd.to_datetime(
                    self._data['Date'], 
                    format='%m/%d/%Y',   # Specify the date format
                    errors='coerce'      # Convert invalid dates to NaT (Not a Time)
                )
            
            return self._data
            
        except Exception as e:
            # Re-raise with a more descriptive error message
            raise Exception(f"Error loading data: {e}")
    
    def get_data(self) -> Optional[pd.DataFrame]:
        """
        Get loaded data without reloading from file
        
        Returns:
            DataFrame containing sales data, or None if not loaded yet
        """
        return self._data
    
    def get_metadata(self) -> Dict[str, Any]:
        """
        Get metadata about the loaded data
        
        Returns:
            Dictionary containing metadata (file name, size, record count, columns)
        """
        return self._metadata
    
    def get_summary(self) -> Dict[str, Any]:
        """
        Get summary statistics of the data
        Provides high-level insights about the dataset
        
        Returns:
            Dictionary containing summary statistics
        """
        # Return empty dictionary if no data is loaded
        if self._data is None:
            return {}
        
        # Compile summary statistics
        return {
            'total_records': len(self._data),  # Total number of records
            'total_columns': len(self._data.columns),  # Total number of columns
            'regions': self._data['Region'].unique().tolist() if 'Region' in self._data.columns else [],  # List of unique regions
            'date_range': {
                'min': self._data['Date'].min() if 'Date' in self._data.columns else None,  # Earliest date
                'max': self._data['Date'].max() if 'Date' in self._data.columns else None   # Latest date
            },
            'total_sales': self._data['TotalPrice'].sum() if 'TotalPrice' in self._data.columns else 0,  # Total revenue
            'unique_products': self._data['ProductName'].nunique() if 'ProductName' in self._data.columns else 0,  # Number of unique products
            'unique_customers': self._data['CustomerID'].nunique() if 'CustomerID' in self._data.columns else 0  # Number of unique customers
        }


# ============================================
# TEST BLOCK - Run this file directly to test
# ============================================

if __name__ == "__main__":
    print("=" * 60)
    print("  🧪 TESTING DATA LOADER")
    print("=" * 60)
    
    # Test with default file path
    test_file = "data/sales_data.csv"
    
    try:
        print(f"\n📁 Loading file: {test_file}")
        loader = DataLoader(test_file)
        data = loader.load()
        
        print("\n✅ Data loaded successfully!")
        print("=" * 60)
        
        # Display metadata
        print("\n📋 METADATA:")
        metadata = loader.get_metadata()
        for key, value in metadata.items():
            print(f"   {key}: {value}")
        
        # Display summary
        print("\n📊 SUMMARY:")
        summary = loader.get_summary()
        for key, value in summary.items():
            if key == 'regions':
                print(f"   {key}: {', '.join(value)}")
            elif key == 'date_range':
                print(f"   {key}: {value}")
            else:
                print(f"   {key}: {value}")
        
        # Display first 5 rows
        print("\n📄 FIRST 5 ROWS:")
        print("-" * 60)
        print(data.head().to_string())
        
        print("\n" + "=" * 60)
        print("  ✅ TEST COMPLETED SUCCESSFULLY")
        print("=" * 60)
        
    except FileNotFoundError as e:
        print(f"\n❌ ERROR: {e}")
        print("\n💡 Please make sure the file exists at: data/sales_data.csv")
        print("   Or create a symbolic link to your actual data file.")
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()