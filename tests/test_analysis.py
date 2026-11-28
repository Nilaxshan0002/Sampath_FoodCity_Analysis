"""
Unit tests for analysis
This module contains unit tests for the analysis strategies and components
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
import pandas as pd
from analysis.strategies import BestsellerAnalysis, RegionalAnalysis, CustomerAnalysis, ProductAnalysis


class TestAnalysis(unittest.TestCase):
    """Test analysis strategies with sample data"""
    
    def setUp(self):
        """Setup test data before each test method runs"""
        # Create a small test DataFrame with sample sales data
        self.test_data = pd.DataFrame({
            'ProductName': ['Product A', 'Product B', 'Product A', 'Product C', 'Product B'],
            'TotalPrice': [100, 200, 150, 300, 100],
            'Region': ['Colombo', 'Colombo', 'Kalutara', 'Galle', 'Matara'],
            'CustomerID': [1, 2, 1, 3, 2],
            'Quantity': [2, 4, 3, 5, 2],
            'Date': pd.to_datetime(['2024-01-01', '2024-01-02', '2024-01-03', 
                                    '2024-01-04', '2024-01-05'])
        })
    
    def test_bestseller_analysis(self):
        """
        Test bestseller analysis functionality
        Verifies that the analysis correctly identifies top-selling products
        """
        # Create an instance of the bestseller analyzer
        analyzer = BestsellerAnalysis()
        
        # Run the analysis on the test data
        result = analyzer.analyze(self.test_data)
        
        # Assert that the result contains expected keys
        self.assertIn('top_products', result)
        self.assertIn('top_product', result)
        
        # Product A has total sales of 250 (100 + 150)
        # Product B has total sales of 300 (200 + 100)
        # Product C has total sales of 300
        # Top product should be Product B or Product C (both 300)
        self.assertIn(result['top_product'], ['Product B', 'Product C'])
    
    def test_regional_analysis(self):
        """
        Test regional analysis functionality
        Verifies that the analysis correctly processes regional data
        """
        # Create an instance of the regional analyzer
        analyzer = RegionalAnalysis()
        
        # Run the analysis on the test data
        result = analyzer.analyze(self.test_data)
        
        # Assert that the result contains expected keys
        self.assertIn('regional_data', result)
        self.assertIn('best_region', result)
        
        # Assert that all regions are present in the results
        self.assertIn('Colombo', result['regional_data'])
        self.assertIn('Kalutara', result['regional_data'])
        self.assertIn('Galle', result['regional_data'])
        self.assertIn('Matara', result['regional_data'])
    
    def test_customer_analysis(self):
        """
        Test customer analysis functionality
        Verifies that the analysis correctly identifies customer segments
        """
        # Create an instance of the customer analyzer
        analyzer = CustomerAnalysis()
        
        # Run the analysis on the test data
        result = analyzer.analyze(self.test_data)
        
        # Assert that the result contains expected keys
        self.assertIn('total_customers', result)
        self.assertIn('total_transactions', result)
        self.assertIn('segments', result)
        
        # Assert that the correct number of customers is identified
        self.assertEqual(result['total_customers'], 3)
        self.assertEqual(result['total_transactions'], 5)
    
    def test_product_analysis(self):
        """
        Test product performance analysis functionality
        Verifies that the analysis correctly tracks product trends
        """
        # Create an instance of the product analyzer
        analyzer = ProductAnalysis()
        
        # Run the analysis on the test data
        result = analyzer.analyze(self.test_data)
        
        # Assert that the result contains expected keys
        self.assertIn('top_performers', result)
        self.assertIn('total_products', result)
        self.assertIn('total_sales', result)
        
        # Assert that the correct number of products is identified
        self.assertEqual(result['total_products'], 3)
    
    def test_bestseller_analysis_empty_data(self):
        """
        Test bestseller analysis with empty data
        Verifies that the analysis handles empty data gracefully
        """
        # Create empty DataFrame
        empty_data = pd.DataFrame(columns=['ProductName', 'TotalPrice'])
        
        # Create an instance of the bestseller analyzer
        analyzer = BestsellerAnalysis()
        
        # Run the analysis on empty data
        result = analyzer.analyze(empty_data)
        
        # Assert that the result is returned (should handle gracefully)
        self.assertIsNotNone(result)
        self.assertIn('top_products', result)
    
    def test_regional_analysis_missing_region(self):
        """
        Test regional analysis with missing region column
        Verifies that the analysis handles missing columns gracefully
        """
        # Create data without Region column
        invalid_data = pd.DataFrame({
            'ProductName': ['Product A', 'Product B'],
            'TotalPrice': [100, 200]
        })
        
        # Create an instance of the regional analyzer
        analyzer = RegionalAnalysis()
        
        # Run the analysis on invalid data
        result = analyzer.analyze(invalid_data)
        
        # Assert that the result is still returned
        self.assertIsNotNone(result)


if __name__ == "__main__":
    unittest.main()