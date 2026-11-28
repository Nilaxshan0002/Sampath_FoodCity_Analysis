"""
Report generator - Facade Pattern Implementation
Provides simplified interface for generating reports in multiple formats
This module implements the Facade pattern to simplify report generation across different formats
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from typing import Dict, Any, Optional
from datetime import datetime
from pathlib import Path
import json
import pandas as pd
import numpy as np

from reports.text_report import TextReport   # Import text report formatter
from reports.json_report import JSONReport   # Import JSON report formatter
from reports.html_report import HTMLReport   # Import HTML report formatter


class ReportGenerator:
    """
    Report Generator - Facade Pattern
    Provides a simplified interface for generating reports in multiple formats
    Acts as a facade that hides the complexity of individual report formatters
    """
    
    def __init__(self):
        """Initialize the ReportGenerator with all available formatters and output directory"""
        # Dictionary of available report formatters
        self._reports = {
            'text': TextReport(),  # Plain text formatter
            'json': JSONReport(),  # JSON formatter
            'html': HTMLReport()   # HTML formatter
        }
        # Create output directory if it doesn't exist
        self._output_dir = Path("reports/")
        self._output_dir.mkdir(exist_ok=True)
    
    def generate(self, results: Dict[str, Any], format: str = 'text') -> str:
        """
        Generate report in specified format
        
        Args:
            results: Analysis results dictionary
            format: Report format ('text', 'json', 'html')
            
        Returns:
            Report content as string
            
        Raises:
            ValueError: If format is not supported
        """
        # Get the appropriate formatter
        formatter = self._reports.get(format.lower())
        if not formatter:
            raise ValueError(f"Unsupported format: {format}. Available: {self.get_available_formats()}")
        
        # For JSON format, clean results first to handle non-serializable types
        if format.lower() == 'json':
            cleaned_results = self._clean_for_json(results)
            return formatter.format(cleaned_results)
        
        # For other formats, use results as-is
        return formatter.format(results)
    
    def save(self, results: Dict[str, Any], format: str = 'text', filename: Optional[str] = None) -> str:
        """
        Generate and save report to file
        
        Args:
            results: Analysis results dictionary
            format: Report format ('text', 'json', 'html')
            filename: Optional filename (auto-generated if not provided)
            
        Returns:
            Path to saved report file
        """
        # Generate report content
        report_content = self.generate(results, format)
        
        # Auto-generate filename if not provided
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            extensions = {'text': 'txt', 'json': 'json', 'html': 'html'}
            filename = f"sales_report_{timestamp}.{extensions.get(format, 'txt')}"
        
        # Write report to file
        filepath = self._output_dir / filename
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(report_content)
        
        return str(filepath)  # Return path as string
    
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
        # Handle None
        if obj is None:
            return None
        
        # Handle pandas DataFrame - convert to list of records
        if isinstance(obj, pd.DataFrame):
            return obj.to_dict('records')
        
        # Handle pandas Series - convert to dictionary
        if isinstance(obj, pd.Series):
            return obj.to_dict()
        
        # Handle pandas Timestamp - convert to ISO format
        if isinstance(obj, (pd.Timestamp, datetime)):
            return obj.isoformat()
        
        # Handle numpy integer types
        if isinstance(obj, np.integer):
            return int(obj)
        
        # Handle numpy floating types
        if isinstance(obj, np.floating):
            return float(obj)
        
        # Handle numpy arrays - convert to list
        if isinstance(obj, np.ndarray):
            return obj.tolist()
        
        # Handle numpy boolean
        if isinstance(obj, np.bool_):
            return bool(obj)
        
        # Handle dictionaries - recursively clean and fix tuple keys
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
                    new_key = key
                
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
    
    def get_available_formats(self) -> list:
        """
        Get list of available report formats
        
        Returns:
            List of format names
        """
        return list(self._reports.keys())
    
    def get_report_summary(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate a summary of all analysis results
        
        Args:
            results: Analysis results dictionary
            
        Returns:
            Summary dictionary with key metrics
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
                # Extract top product if available
                if 'top_product' in result:
                    summary[f'{analysis_type}_top_product'] = result.get('top_product')
                # Extract best region if available
                if 'best_region' in result:
                    summary[f'{analysis_type}_best_region'] = result.get('best_region')
        
        return summary
    
    def generate_multi_format(self, results: Dict[str, Any], formats: Optional[list] = None) -> Dict[str, str]:
        """
        Generate reports in multiple formats simultaneously
        
        Args:
            results: Analysis results dictionary
            formats: List of formats to generate (default: all available)
            
        Returns:
            Dictionary mapping format to filepath
        """
        # Use all formats if none specified
        if formats is None:
            formats = self.get_available_formats()
        
        generated = {}
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Generate each format
        for format_type in formats:
            if format_type.lower() in self._reports:
                # Generate filename based on format
                filename = f"sales_report_{timestamp}.{format_type if format_type != 'text' else 'txt'}"
                # Save report and store filepath
                filepath = self.save(results, format_type, filename)
                generated[format_type] = filepath
        
        return generated


# ============================================
# TEST BLOCK - Run this file directly to test
# ============================================

if __name__ == "__main__":
    print("=" * 60)
    print("  📝 TESTING REPORT GENERATOR")
    print("=" * 60)
    
    # Sample results for testing
    sample_results = {
        'bestseller': {
            'name': 'bestseller',
            'summary': 'Top product: Apple with $1250.00 in sales',
            'top_product': 'Apple',
            'total_sales': 5000.0,
            'total_products': 45,
            'top_products': {
                'Apple': {'sum': 1250.0, 'mean': 125.0, 'count': 10},
                'Banana': {'sum': 800.0, 'mean': 100.0, 'count': 8},
                'Orange': {'sum': 600.0, 'mean': 75.0, 'count': 8}
            }
        },
        'regional': {
            'name': 'regional',
            'best_region': 'Colombo',
            'total_sales': 11000.0,
            'region_count': 4,
            'regional_data': {
                'Colombo': {'total_sales': 5000.0, 'market_share': 45.5},
                'Kalutara': {'total_sales': 3000.0, 'market_share': 27.3},
                'Galle': {'total_sales': 2000.0, 'market_share': 18.2},
                'Matara': {'total_sales': 1000.0, 'market_share': 9.1}
            }
        }
    }
    
    print("\n📊 Sample Results:")
    for key in sample_results.keys():
        print(f"   - {key}")
    
    generator = ReportGenerator()
    
    print("\n📋 Available formats:")
    formats = generator.get_available_formats()
    for fmt in formats:
        print(f"   - {fmt.upper()}")
    
    # Test each format
    print("\n" + "=" * 60)
    print("  📄 GENERATING REPORTS")
    print("=" * 60)
    
    for fmt in formats:
        try:
            print(f"\n📝 Generating {fmt.upper()} report...")
            
            if fmt == 'text':
                report = generator.generate(sample_results, fmt)
                print(f"   ✅ Generated {len(report)} characters")
                print(f"   📄 Preview (first 10 lines):")
                preview_lines = report.split('\n')[:10]
                for line in preview_lines:
                    print(f"      {line[:80]}")
                if len(report.split('\n')) > 10:
                    print("      ...")
            
            elif fmt == 'json':
                report = generator.generate(sample_results, fmt)
                print(f"   ✅ Generated {len(report)} characters")
                print(f"   📄 Preview:")
                preview = report[:400]
                print(f"      {preview}...")
            
            elif fmt == 'html':
                report = generator.generate(sample_results, fmt)
                print(f"   ✅ Generated {len(report)} characters")
                print(f"   📄 HTML report ready")
            
            # Save report
            filepath = generator.save(sample_results, fmt)
            print(f"   💾 Saved to: {filepath}")
            
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    print("\n" + "=" * 60)
    print("  ✅ REPORT GENERATOR TEST COMPLETED SUCCESSFULLY")
    print("=" * 60)