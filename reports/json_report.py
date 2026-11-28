"""
JSON report formatter
Handles conversion of analysis results to JSON format with proper serialization
This module provides JSON formatting with support for various data types including pandas and numpy objects
"""

import json
from typing import Dict, Any, List, Union
from datetime import datetime
import pandas as pd
import numpy as np


class JSONReport:
    """
    Generate JSON format reports with proper serialization
    Handles conversion of various Python objects to JSON-serializable formats
    """
    
    def format(self, results: Dict[str, Any]) -> str:
        """
        Format results as JSON
        
        Args:
            results: Analysis results dictionary containing various data types
            
        Returns:
            JSON string representation of the report
        """
        # Clean results to handle non-serializable types (pandas, numpy, dates, etc.)
        cleaned_results = self._clean_for_json(results)
        
        # Build report structure with title and timestamp
        report = {
            'title': 'Sampath Food City Sales Analysis Report',
            'generated': datetime.now().isoformat(),  # ISO format timestamp
            'results': cleaned_results
        }
        
        # Convert to JSON with indentation for readability
        return json.dumps(report, indent=2, default=str)
    
    def _clean_for_json(self, obj: Any) -> Any:
        """
        Recursively clean objects for JSON serialization
        
        Handles:
        - Tuple keys → Convert to strings
        - Pandas DataFrame/Series → Convert to dict/list
        - NumPy types → Convert to Python types
        - DateTime objects → Convert to ISO format
        - Custom objects → Convert to string
        
        Args:
            obj: Object to clean (any type)
            
        Returns:
            JSON-serializable version of the object
        """
        # Handle None values
        if obj is None:
            return None
        
        # Handle pandas DataFrame - convert to list of records
        if isinstance(obj, pd.DataFrame):
            return obj.to_dict('records')
        
        # Handle pandas Series - convert to dictionary
        if isinstance(obj, pd.Series):
            return obj.to_dict()
        
        # Handle pandas Timestamp - convert to ISO format string
        if isinstance(obj, (pd.Timestamp, datetime)):
            return obj.isoformat()
        
        # Handle numpy integer types - convert to Python int
        if isinstance(obj, np.integer):
            return int(obj)
        
        # Handle numpy floating types - convert to Python float
        if isinstance(obj, np.floating):
            return float(obj)
        
        # Handle numpy arrays - convert to Python list
        if isinstance(obj, np.ndarray):
            return obj.tolist()
        
        # Handle numpy boolean - convert to Python bool
        if isinstance(obj, np.bool_):
            return bool(obj)
        
        # Handle dictionaries - recursively clean values and fix tuple keys
        if isinstance(obj, dict):
            cleaned = {}
            for key, value in obj.items():
                # Convert tuple keys to string representation
                if isinstance(key, tuple):
                    new_key = str(key)
                # Convert numeric/boolean keys to string
                elif isinstance(key, (int, float, bool)):
                    new_key = str(key)
                else:
                    new_key = key  # Keep other keys as-is
                
                # Recursively clean the value
                cleaned[new_key] = self._clean_for_json(value)
            return cleaned
        
        # Handle lists and tuples - recursively clean each item
        if isinstance(obj, (list, tuple)):
            return [self._clean_for_json(item) for item in obj]
        
        # Handle other non-serializable types
        if not isinstance(obj, (str, int, float, bool)):
            try:
                # Test if it's serializable
                json.dumps(obj)
                return obj
            except (TypeError, ValueError):
                # Convert to string as fallback
                return str(obj)
        
        # Return primitive types as-is
        return obj


class JSONReportExtended(JSONReport):
    """
    Extended JSON report with additional features
    Includes summary and metadata beyond the basic report
    """
    
    def format(self, results: Dict[str, Any]) -> str:
        """
        Format results with additional metadata and summary
        
        Args:
            results: Analysis results dictionary
            
        Returns:
            JSON string with enhanced report including summary
        """
        # Clean results first to handle non-serializable types
        cleaned = self._clean_for_json(results)
        
        # Build comprehensive report with extra fields
        report = {
            'report_title': 'Sampath Food City Sales Analysis Report',
            'generated_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),  # Formatted timestamp
            'timestamp': datetime.now().isoformat(),  # ISO timestamp
            'analysis_summary': self._generate_summary(cleaned),  # Summary of all analyses
            'analysis_results': cleaned  # Full detailed results
        }
        
        # Convert to JSON with indentation
        return json.dumps(report, indent=2, default=str)
    
    def _generate_summary(self, results: Dict) -> Dict:
        """
        Generate a summary of all analysis results
        
        Args:
            results: Cleaned results dictionary
            
        Returns:
            Dictionary containing summary metrics
        """
        summary = {
            'total_analyses': len(results),  # Total number of analysis types
            'analysis_types': list(results.keys()),  # List of analysis type names
            'generated_at': datetime.now().isoformat()  # Summary generation timestamp
        }
        
        # Extract key metrics from each analysis result
        for analysis_type, result in results.items():
            if isinstance(result, dict):
                # Extract summary string if available
                if 'summary' in result:
                    summary[f'{analysis_type}_summary'] = result.get('summary')
                # Extract total sales if available
                if 'total_sales' in result:
                    summary[f'{analysis_type}_total_sales'] = result.get('total_sales')
                # Extract total products if available
                if 'total_products' in result:
                    summary[f'{analysis_type}_total_products'] = result.get('total_products')
                # Extract total customers if available
                if 'total_customers' in result:
                    summary[f'{analysis_type}_total_customers'] = result.get('total_customers')
        
        return summary


# ============================================
# USAGE EXAMPLE
# ============================================

def demo_json_report():
    """Demonstrate JSON report generation with sample data"""
    
    # Sample results with tuple keys that might cause serialization issues
    sample_results = {
        'bestseller': {
            'name': 'bestseller',
            'summary': 'Top product: Apple with 1250.00 in sales',
            'top_products': {
                ('Apple', 1): {'sum': 1250.0, 'mean': 125.0, 'count': 10},  # Tuple key
                ('Banana', 2): {'sum': 800.0, 'mean': 100.0, 'count': 8}     # Tuple key
            },
            'top_10_contribution': 45.5
        },
        'regional': {
            'name': 'regional',
            'regional_data': {
                'Colombo': {'total_sales': 5000.0, 'avg_sales': 125.0, 'market_share': 45.5},
                'Kalutara': {'total_sales': 3000.0, 'avg_sales': 100.0, 'market_share': 27.3}
            },
            'best_region': 'Colombo'
        }
    }
    
    # Create JSON report and format results
    report = JSONReport()
    json_output = report.format(sample_results)
    
    print("=" * 60)
    print("  JSON REPORT DEMO")
    print("=" * 60)
    print(json_output)  # Print formatted JSON
    print("=" * 60)


if __name__ == "__main__":
    # Run demo when script is executed directly
    demo_json_report()