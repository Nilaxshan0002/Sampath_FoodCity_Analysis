"""
Sales Repository - Data access layer (Singleton Pattern)
This module provides a singleton repository for centralized data access and management
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
from typing import Dict, List, Optional
from data.data_loader import DataLoader
from data.data_cleaner import DataCleaner
from data.data_validator import DataValidator


class SalesRepository:
    """
    Sales Repository - Singleton Pattern
    Single instance for data access throughout the application
    Ensures only one instance manages data across the entire application
    """
    
    _instance = None        # Class variable to hold the single instance
    _initialized = False    # Flag to prevent re-initialization
    
    def __new__(cls):
        """Override __new__ to implement Singleton pattern"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)  # Create instance only once
        return cls._instance
    
    def __init__(self):
        """Initialize repository with empty data structures (only once)"""
        if not self._initialized:
            self._data = None          # Raw data storage
            self._clean_data = None    # Cleaned data storage
            self._summary = {}         # Summary statistics (empty dict by default)
            self._initialized = True   # Mark as initialized
    
    def load_data(self, file_path: str) -> bool:
        """
        Load data from CSV file
        Performs loading, validation, and cleaning in sequence
        
        Args:
            file_path: Path to CSV file
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Step 1: Load data using DataLoader
            loader = DataLoader(file_path)
            self._data = loader.load()
            
            # Step 2: Validate data using DataValidator
            validator = DataValidator()
            is_valid, results = validator.validate_all(self._data)
            
            # If validation fails, print errors and return False
            if not is_valid:
                print("Data validation failed:")
                for error in results.get('errors', []):
                    print(f"  - {error}")
                return False
            
            # Step 3: Clean data using DataCleaner
            cleaner = DataCleaner()
            self._clean_data = cleaner.clean(self._data)
            
            # Step 4: Get summary statistics
            self._summary = loader.get_summary()
            
            # Print success message with statistics
            print(f"✅ Data loaded successfully!")
            print(f"   Records: {len(self._clean_data)}")
            print(f"   Cleaning Report: {cleaner.get_report()}")
            
            return True
            
        except Exception as e:
            print(f"Error loading data: {e}")
            return False
    
    def get_data(self) -> Optional[pd.DataFrame]:
        """Get raw (uncleaned) data"""
        return self._data
    
    def get_clean_data(self) -> Optional[pd.DataFrame]:
        """Get cleaned data"""
        return self._clean_data
    
    def get_summary(self) -> Dict:
        """
        Get data summary statistics
        
        Returns:
            Dictionary with summary statistics or empty dict if no data loaded
        """
        if self._summary is None:
            return {}  # ✅ Return empty dict instead of None
        return self._summary
    
    def get_transactions(self) -> List[Dict]:
        """Get all transactions as list of dictionaries"""
        if self._clean_data is None:
            return []
        return self._clean_data.to_dict('records')  # Convert DataFrame to list of dicts
    
    def get_products(self) -> List[str]:
        """Get unique product names"""
        if self._clean_data is None or 'ProductName' not in self._clean_data.columns:
            return []
        return self._clean_data['ProductName'].unique().tolist()  # Get unique products
    
    def get_regions(self) -> List[str]:
        """Get unique regions"""
        if self._clean_data is None or 'Region' not in self._clean_data.columns:
            return []
        return self._clean_data['Region'].unique().tolist()  # Get unique regions
    
    def filter_by_region(self, region: str) -> pd.DataFrame:
        """Filter data by region"""
        if self._clean_data is None or 'Region' not in self._clean_data.columns:
            return pd.DataFrame()  # Return empty DataFrame if no data
        return self._clean_data[self._clean_data['Region'] == region]  # Filter by region
    
    def filter_by_product(self, product_name: str) -> pd.DataFrame:
        """Filter data by product name"""
        if self._clean_data is None or 'ProductName' not in self._clean_data.columns:
            return pd.DataFrame()  # Return empty DataFrame if no data
        return self._clean_data[self._clean_data['ProductName'] == product_name]  # Filter by product


# ============================================
# TEST BLOCK - Run this file directly to test
# ============================================

if __name__ == "__main__":
    print("=" * 60)
    print("  🏪 TESTING SALES REPOSITORY")
    print("=" * 60)
    
    # Check if data directory exists
    if not os.path.exists("data"):
        print("\n❌ ERROR: 'data' folder not found!")
        print("💡 Please create a 'data' folder in the project root.")
        print("💡 And place your CSV file inside it.")
        sys.exit(1)
    
    # List available CSV files in data folder
    print("\n📁 Available CSV files in data/ folder:")
    csv_files = [f for f in os.listdir("data") if f.endswith('.csv')]
    if csv_files:
        for i, file in enumerate(csv_files, 1):
            print(f"   {i}. {file}")
    else:
        print("   ❌ No CSV files found in data/ folder!")
        print("💡 Please place your CSV file in the data/ folder.")
        sys.exit(1)
    
    # Use your actual file name
    test_file = "data/supermarket_sales.csv"
    
    # Check if your specific file exists
    if not os.path.exists(test_file):
        print(f"\n⚠️ File not found: {test_file}")
        print("💡 Using the first available CSV file instead...")
        test_file = f"data/{csv_files[0]}"
    
    print(f"\n📁 Using file: {test_file}")
    
    try:
        # Create repository instance (Singleton ensures only one instance)
        repo = SalesRepository()
        
        # Load data from CSV file
        success = repo.load_data(test_file)
        
        if success:
            print("\n" + "=" * 60)
            print("  📊 REPOSITORY SUMMARY")
            print("=" * 60)
            
            # Get and display summary statistics
            summary = repo.get_summary()
            if summary:
                print(f"\n📋 General Information:")
                print(f"   Total Records: {summary.get('total_records', 0)}")
                print(f"   Total Columns: {summary.get('total_columns', 0)}")
                print(f"   Total Sales: ${summary.get('total_sales', 0):,.2f}")
                print(f"   Unique Products: {summary.get('unique_products', 0)}")
                print(f"   Unique Customers: {summary.get('unique_customers', 0)}")
                print(f"   Regions: {', '.join(summary.get('regions', []))}")
            
            # Test get_products method
            print(f"\n🏷️ Products (first 5):")
            products = repo.get_products()
            for i, product in enumerate(products[:5], 1):
                print(f"   {i}. {product}")
            if len(products) > 5:
                print(f"   ... and {len(products) - 5} more")
            
            # Test get_regions method
            print(f"\n🌍 Regions:")
            regions = repo.get_regions()
            for region in regions:
                print(f"   - {region}")
            
            # Test filter_by_region method
            if regions:
                print(f"\n📊 Filtering by region: {regions[0]}")
                filtered = repo.filter_by_region(regions[0])
                print(f"   Found {len(filtered)} records in {regions[0]}")
            
            # Test filter_by_product method
            if products:
                print(f"\n📊 Filtering by product: {products[0]}")
                filtered = repo.filter_by_product(products[0])
                print(f"   Found {len(filtered)} records for {products[0]}")
            
            # Test get_transactions method
            print(f"\n📄 Transactions (first 3):")
            transactions = repo.get_transactions()
            for i, trans in enumerate(transactions[:3], 1):
                print(f"   {i}. Transaction ID: {trans.get('Transaction ID', 'N/A')}")
                print(f"      Product: {trans.get('ProductName', 'N/A')}")
                print(f"      Amount: ${trans.get('TotalPrice', 0):,.2f}")
                print(f"      Region: {trans.get('Region', 'N/A')}")
            
            print("\n" + "=" * 60)
            print("  ✅ REPOSITORY TEST COMPLETED SUCCESSFULLY")
            print("=" * 60)
            
        else:
            print("\n❌ Failed to load data.")
            
    except FileNotFoundError as e:
        print(f"\n❌ ERROR: File not found - {test_file}")
        print("\n💡 Please make sure the file exists in the data/ folder.")
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()