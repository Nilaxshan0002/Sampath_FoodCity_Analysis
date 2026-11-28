"""
Data validator module - Validates data integrity
This module provides functionality for validating sales data against schema, type, and business rules
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
from typing import Dict, List, Tuple


class DataValidator:
    """
    Validate sales data
    Performs schema validation, data type validation, and business rule validation
    """
    
    def __init__(self):
        """Initialize the DataValidator with empty validation results"""
        # Dictionary to store all validation results
        self.validation_results = {
            'schema_valid': False,      # Flag indicating if schema validation passed
            'types_valid': False,       # Flag indicating if type validation passed
            'business_valid': False,    # Flag indicating if business rule validation passed
            'errors': [],               # List of validation errors (critical)
            'warnings': []              # List of validation warnings (non-critical)
        }
    
    def validate_all(self, data: pd.DataFrame) -> Tuple[bool, Dict]:
        """
        Run all validations in sequence
        
        Args:
            data: DataFrame to validate
            
        Returns:
            Tuple of (is_valid, validation_results)
            - is_valid: Boolean indicating if all validations passed
            - validation_results: Dictionary containing detailed results
        """
        # Run each validation step
        schema_valid = self.validate_schema(data)        # Check required columns exist
        types_valid = self.validate_types(data)          # Check data types are correct
        business_valid = self.validate_business_rules(data)  # Check business rules
        
        # All validations must pass for overall validity
        all_valid = schema_valid and types_valid and business_valid
        
        return all_valid, self.validation_results
    
    def validate_schema(self, data: pd.DataFrame) -> bool:
        """
        Validate required columns exist in the DataFrame
        
        Args:
            data: DataFrame to validate
            
        Returns:
            Boolean indicating if all required columns are present
        """
        # Define the required columns that must be present
        required = [
            'Transaction ID',   # Unique transaction identifier
            'CustomerID',       # Unique customer identifier
            'ProductID',        # Unique product identifier
            'ProductName',      # Product name/description
            'Quantity',         # Quantity purchased
            'PriceperUnit',     # Price per unit
            'Date',             # Transaction date
            'TotalPrice',       # Total price
            'Region'            # Geographic region
        ]
        
        # Find any missing required columns
        missing = [col for col in required if col not in data.columns]
        
        # If missing columns found, add to errors and mark as invalid
        if missing:
            self.validation_results['errors'].append(f"Missing columns: {', '.join(missing)}")
            self.validation_results['schema_valid'] = False
            return False
        
        # All required columns present
        self.validation_results['schema_valid'] = True
        return True
    
    def validate_types(self, data: pd.DataFrame) -> bool:
        """
        Validate data types of columns
        
        Args:
            data: DataFrame to validate
            
        Returns:
            Boolean indicating if all data types are correct
        """
        is_valid = True
        
        # Check numeric columns - attempt to convert if possible
        numeric_cols = ['Transaction ID', 'CustomerID', 'ProductID', 'Quantity', 'PriceperUnit', 'TotalPrice']
        for col in numeric_cols:
            if col in data.columns and not pd.api.types.is_numeric_dtype(data[col]):
                try:
                    # Try to convert to numeric type
                    data[col] = pd.to_numeric(data[col])
                except:
                    # If conversion fails, add warning and mark as invalid
                    self.validation_results['warnings'].append(f"Column '{col}' is not numeric")
                    is_valid = False
        
        # Check date column - verify it can be converted to datetime
        if 'Date' in data.columns:
            try:
                pd.to_datetime(data['Date'])
            except:
                # If conversion fails, add warning and mark as invalid
                self.validation_results['warnings'].append("Date column has invalid dates")
                is_valid = False
        
        # Store the validation result
        self.validation_results['types_valid'] = is_valid
        return is_valid
    
    def validate_business_rules(self, data: pd.DataFrame) -> bool:
        """
        Validate business rules and data constraints
        
        Args:
            data: DataFrame to validate
            
        Returns:
            Boolean indicating if all business rules pass
        """
        is_valid = True
        
        # Check for negative quantities (should never happen)
        if 'Quantity' in data.columns and (data['Quantity'] < 0).any():
            self.validation_results['errors'].append("Negative quantities found")
            is_valid = False
        
        # Check for negative prices (should never happen)
        if 'TotalPrice' in data.columns and (data['TotalPrice'] < 0).any():
            self.validation_results['errors'].append("Negative prices found")
            is_valid = False
        
        # ✅ FIX: Check regions against valid list - MARK AS FAILURE
        if 'Region' in data.columns:
            valid_regions = ['Colombo', 'Kalutara', 'Galle', 'Matara']
            # Find any regions not in the valid list
            invalid_regions = data[~data['Region'].isin(valid_regions)]['Region'].unique()
            if len(invalid_regions) > 0:
                # ✅ Changed from warning to ERROR and mark as invalid
                self.validation_results['errors'].append(f"Invalid regions found: {list(invalid_regions)}")
                is_valid = False  # ← This is the key fix!
        
        # Store the validation result
        self.validation_results['business_valid'] = is_valid
        return is_valid
    
    def get_results(self) -> Dict:
        """
        Get validation results
        
        Returns:
            Dictionary containing all validation results
        """
        return self.validation_results


# ============================================
# TEST BLOCK - Run this file directly to test
# ============================================

if __name__ == "__main__":
    print("=" * 60)
    print("  ✅ TESTING DATA VALIDATOR")
    print("=" * 60)
    
    # Test with default file path
    test_file = "data/supermarket_sales.csv"
    
    try:
        print(f"\n📁 Loading file: {test_file}")
        data = pd.read_csv(test_file)
        print(f"📊 Data loaded: {len(data)} records, {len(data.columns)} columns")
        
        # Show original data info
        print("\n📋 DATA INFO:")
        print(f"   Columns: {', '.join(data.columns)}")
        print(f"   Missing values: {data.isnull().sum().sum()}")
        print(f"   Data types:")
        for col, dtype in data.dtypes.items():
            print(f"      {col}: {dtype}")
        
        # Run validation
        print("\n🔍 Running data validation...")
        validator = DataValidator()
        is_valid, results = validator.validate_all(data)
        
        print("\n" + "=" * 60)
        print("  📋 VALIDATION RESULTS")
        print("=" * 60)
        
        print(f"\n✅ Overall Status: {'PASSED' if is_valid else 'FAILED'}")
        print("-" * 40)
        
        # Display each validation result
        print(f"\n📌 Schema Validation: {'✅ PASSED' if results['schema_valid'] else '❌ FAILED'}")
        print(f"📌 Type Validation: {'✅ PASSED' if results['types_valid'] else '❌ FAILED'}")
        print(f"📌 Business Rules: {'✅ PASSED' if results['business_valid'] else '❌ FAILED'}")
        
        # Display errors and warnings
        if results['errors']:
            print(f"\n❌ ERRORS ({len(results['errors'])}):")
            for error in results['errors']:
                print(f"   - {error}")
        else:
            print("\n✅ No errors found")
        
        if results['warnings']:
            print(f"\n⚠️ WARNINGS ({len(results['warnings'])}):")
            for warning in results['warnings']:
                print(f"   - {warning}")
        else:
            print("\n✅ No warnings found")
        
        # Show summary
        print("\n" + "=" * 60)
        print("  📊 VALIDATION SUMMARY")
        print("=" * 60)
        
        if is_valid:
            print("\n✅ All validations passed! Data is ready for analysis.")
        else:
            print("\n❌ Some validations failed. Please fix the issues above.")
        
        print("\n" + "=" * 60)
        print("  ✅ TEST COMPLETED SUCCESSFULLY")
        print("=" * 60)
        
    except FileNotFoundError as e:
        print(f"\n❌ ERROR: File not found - {test_file}")
        print("\n💡 Please make sure the file exists at: data/supermarket_sales.csv")
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()