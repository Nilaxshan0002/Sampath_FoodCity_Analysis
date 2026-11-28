"""
Data cleaner module - Cleans and preprocesses data
This module provides functionality for cleaning and preprocessing sales data
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
import numpy as np
from typing import Dict, Any


class DataCleaner:
    """
    Clean and preprocess sales data
    Handles duplicate removal, missing values, format standardization, and validation
    """
    
    def __init__(self):
        """Initialize the DataCleaner with an empty cleaning report"""
        # Dictionary to track all cleaning operations performed
        self._cleaning_report = {
            'initial_rows': 0,           # Number of rows before cleaning
            'final_rows': 0,             # Number of rows after cleaning
            'duplicates_removed': 0,      # Count of duplicate records removed
            'missing_handled': 0,         # Count of missing values handled
            'transformations': []         # List of transformations applied
        }
    
    def clean(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Clean the data through a pipeline of operations
        Applies multiple cleaning steps in sequence
        
        Args:
            data: Raw DataFrame to clean
            
        Returns:
            Cleaned DataFrame
        """
        # Record the initial row count
        self._cleaning_report['initial_rows'] = len(data)
        
        # Copy data to avoid modifying the original DataFrame
        df = data.copy()
        
        # Apply cleaning steps in a pipeline
        df = self._remove_duplicates(df)      # Remove duplicate records
        df = self._handle_missing_values(df)  # Handle null/missing values
        df = self._standardize_formats(df)    # Standardize text and numeric formats
        df = self._validate_ranges(df)        # Validate and correct data ranges
        df = self._add_derived_columns(df)    # Add derived columns for analysis
        
        # Record the final row count after cleaning
        self._cleaning_report['final_rows'] = len(df)
        
        return df
    
    def _remove_duplicates(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Remove duplicate transactions based on Transaction ID
        
        Args:
            data: DataFrame to remove duplicates from
            
        Returns:
            DataFrame with duplicates removed
        """
        initial_count = len(data)
        # Keep first occurrence and drop duplicates based on Transaction ID
        data = data.drop_duplicates(subset=['Transaction ID'], keep='first')
        # Calculate how many duplicates were removed
        removed = initial_count - len(data)
        self._cleaning_report['duplicates_removed'] = removed
        # Log the operation if any duplicates were removed
        if removed > 0:
            self._cleaning_report['transformations'].append(f"Removed {removed} duplicate records")
        return data
    
    def _handle_missing_values(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Handle missing values in the dataset
        - Numeric columns: fill with median value
        - Text columns: fill with mode or 'Unknown'
        
        Args:
            data: DataFrame with missing values
            
        Returns:
            DataFrame with missing values handled
        """
        missing_handled = 0
        
        # Numeric columns - fill missing values with median
        numeric_cols = ['Quantity', 'PriceperUnit', 'TotalPrice']
        for col in numeric_cols:
            if col in data.columns and data[col].isna().any():
                median_val = data[col].median()  # Calculate median
                missing_count = data[col].isna().sum()  # Count missing values
                data[col] = data[col].fillna(median_val)  # Fill with median
                missing_handled += missing_count
        
        # Text columns - fill missing values with mode or 'Unknown'
        text_cols = ['ProductName', 'Region']
        for col in text_cols:
            if col in data.columns and data[col].isna().any():
                # Get mode (most frequent value) or use 'Unknown'
                mode_val = data[col].mode().iloc[0] if not data[col].mode().empty else 'Unknown'
                missing_count = data[col].isna().sum()
                data[col] = data[col].fillna(mode_val)  # Fill with mode
                missing_handled += missing_count
        
        # Update cleaning report with missing values handled
        self._cleaning_report['missing_handled'] = missing_handled
        if missing_handled > 0:
            self._cleaning_report['transformations'].append(f"Handled {missing_handled} missing values")
        return data
    
    def _standardize_formats(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Standardize text and numeric formats
        - Text: strip whitespace and convert to title case
        - Prices: round to 2 decimal places
        
        Args:
            data: DataFrame to standardize
            
        Returns:
            DataFrame with standardized formats
        """
        # Standardize text columns: strip whitespace and convert to title case
        text_cols = ['ProductName', 'Region']
        for col in text_cols:
            if col in data.columns:
                data[col] = data[col].astype(str).str.strip()  # Remove leading/trailing whitespace
                data[col] = data[col].str.title()  # Convert to title case
        
        # Round price columns to 2 decimal places
        price_cols = ['PriceperUnit', 'TotalPrice']
        for col in price_cols:
            if col in data.columns:
                data[col] = data[col].round(2)
        
        # Log the transformation
        self._cleaning_report['transformations'].append("Standardized text and price formats")
        return data
    
    def _validate_ranges(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Validate and correct data ranges
        - Quantity: must be between 0 and 1000
        - PriceperUnit: must be >= 0
        - TotalPrice: must be >= 0
        
        Args:
            data: DataFrame to validate
            
        Returns:
            DataFrame with corrected ranges
        """
        # Quantity must be positive and not exceed 1000
        if 'Quantity' in data.columns:
            data.loc[data['Quantity'] < 0, 'Quantity'] = 0  # Replace negative with 0
            data.loc[data['Quantity'] > 1000, 'Quantity'] = 1000  # Cap at 1000
        
        # Price must be positive
        if 'PriceperUnit' in data.columns:
            data.loc[data['PriceperUnit'] < 0, 'PriceperUnit'] = 0  # Replace negative with 0
        
        # TotalPrice must be positive
        if 'TotalPrice' in data.columns:
            data.loc[data['TotalPrice'] < 0, 'TotalPrice'] = 0  # Replace negative with 0
        
        # Log the transformation
        self._cleaning_report['transformations'].append("Validated and corrected data ranges")
        return data
    
    def _add_derived_columns(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Add derived columns for analysis
        - Time-based: Month, Year, Quarter, DayOfWeek
        - Calculated: AvgPricePerUnit
        
        Args:
            data: DataFrame to add columns to
            
        Returns:
            DataFrame with additional derived columns
        """
        # Add time-based columns if Date column exists
        if 'Date' in data.columns:
            data['Month'] = data['Date'].dt.month  # Extract month number (1-12)
            data['Year'] = data['Date'].dt.year   # Extract year
            data['Quarter'] = ((data['Month'] - 1) // 3 + 1)  # Calculate quarter (1-4)
            data['DayOfWeek'] = data['Date'].dt.day_name()  # Extract day name (Monday, Tuesday, etc.)
            self._cleaning_report['transformations'].append("Added derived columns: Month, Year, Quarter, DayOfWeek")
        
        # Add average price per unit if Quantity and TotalPrice exist
        if 'Quantity' in data.columns and 'TotalPrice' in data.columns:
            data['AvgPricePerUnit'] = (data['TotalPrice'] / data['Quantity']).round(2)
            # Handle division by zero (when Quantity is 0)
            data.loc[data['Quantity'] == 0, 'AvgPricePerUnit'] = 0
            self._cleaning_report['transformations'].append("Added AvgPricePerUnit column")
        
        return data
    
    def get_report(self) -> Dict[str, Any]:
        """
        Get cleaning report showing all operations performed
        
        Returns:
            Dictionary containing the cleaning report
        """
        return self._cleaning_report


# ============================================
# TEST BLOCK - Run this file directly to test
# ============================================

if __name__ == "__main__":
    print("=" * 60)
    print("  🧹 TESTING DATA CLEANER")
    print("=" * 60)
    
    # Test with default file path
    test_file = "data/sales_data.csv"
    
    try:
        print(f"\n📁 Loading file: {test_file}")
        data = pd.read_csv(test_file)
        print(f"📊 Original data: {len(data)} records, {len(data.columns)} columns")
        
        # Show original data info
        print("\n📋 ORIGINAL DATA INFO:")
        print(f"   Columns: {', '.join(data.columns)}")
        print(f"   Missing values: {data.isnull().sum().sum()}")
        
        # Clean the data
        print("\n🧹 Running data cleaner...")
        cleaner = DataCleaner()
        cleaned_data = cleaner.clean(data)
        
        print("\n✅ Data cleaning completed!")
        print("=" * 60)
        
        # Display cleaning report
        print("\n📋 CLEANING REPORT:")
        report = cleaner.get_report()
        for key, value in report.items():
            if key == 'transformations':
                print(f"   {key}:")
                for trans in value:
                    print(f"      - {trans}")
            else:
                print(f"   {key}: {value}")
        
        # Display cleaned data info
        print("\n📊 CLEANED DATA INFO:")
        print(f"   Total records: {len(cleaned_data)}")
        print(f"   Total columns: {len(cleaned_data.columns)}")
        print(f"   Missing values: {cleaned_data.isnull().sum().sum()}")
        print(f"   Columns: {', '.join(cleaned_data.columns)}")
        
        # Display first 5 rows
        print("\n📄 FIRST 5 ROWS AFTER CLEANING:")
        print("-" * 60)
        print(cleaned_data.head().to_string())
        
        print("\n" + "=" * 60)
        print("  ✅ TEST COMPLETED SUCCESSFULLY")
        print("=" * 60)
        
    except FileNotFoundError as e:
        print(f"\n❌ ERROR: File not found - {test_file}")
        print("\n💡 Please make sure the file exists at: data/sales_data.csv")
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()