"""
Integration tests
This module contains integration tests that verify the interaction between multiple components
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
import pandas as pd
from repository.sales_repository import SalesRepository
from analysis.strategies import BestsellerAnalysis, RegionalAnalysis, CustomerAnalysis, ProductAnalysis
from reports.report_generator import ReportGenerator


class TestIntegration(unittest.TestCase):
    """Integration tests for the complete system pipeline"""
    
    def setUp(self):
        """Setup test environment before each test method runs"""
        # Create a SalesRepository instance for testing
        self.repository = SalesRepository()
        self.test_file = "data/supermarket_sales.csv"
    
    def test_full_pipeline(self):
        """
        Test full data pipeline from loading to processing
        Verifies that all components work together correctly
        """
        # Step 1: Load data using the repository
        success = self.repository.load_data(self.test_file)
        
        # Assert that data loading was successful
        self.assertTrue(success)
        
        # Step 2: Get cleaned data from the repository
        data = self.repository.get_clean_data()
        
        # Assert that data is not None and contains records
        self.assertIsNotNone(data)
        self.assertTrue(len(data) > 0)
        
        # Step 3: Verify that required columns exist in the data
        columns = data.columns.tolist()
        
        # Check for essential columns that should be present
        self.assertIn('ProductName', columns)
        self.assertIn('TotalPrice', columns)
        self.assertIn('Region', columns)
        self.assertIn('Transaction ID', columns)
        self.assertIn('CustomerID', columns)
    
    def test_analysis_pipeline(self):
        """
        Test analysis pipeline from data loading to analysis results
        Verifies that analysis components work with repository data
        """
        # Step 1: Load data
        success = self.repository.load_data(self.test_file)
        self.assertTrue(success)
        
        # Step 2: Get clean data
        data = self.repository.get_clean_data()
        self.assertIsNotNone(data)
        
        # Step 3: Run Bestseller Analysis
        analyzer = BestsellerAnalysis()
        result = analyzer.analyze(data)
        
        # Verify analysis results
        self.assertIsNotNone(result)
        self.assertIn('top_products', result)
        self.assertIn('top_product', result)
        self.assertIn('summary', result)
    
    def test_regional_analysis_pipeline(self):
        """
        Test regional analysis pipeline
        Verifies regional analysis works with repository data
        """
        # Load data
        self.repository.load_data(self.test_file)
        data = self.repository.get_clean_data()
        
        # Run Regional Analysis
        analyzer = RegionalAnalysis()
        result = analyzer.analyze(data)
        
        # Verify regional results
        self.assertIsNotNone(result)
        self.assertIn('regional_data', result)
        self.assertIn('best_region', result)
        self.assertIn('total_sales', result)
        
        # Check that regions exist in results
        regions = list(result['regional_data'].keys())
        self.assertTrue(len(regions) > 0)
    
    def test_customer_analysis_pipeline(self):
        """
        Test customer analysis pipeline
        Verifies customer analysis works with repository data
        """
        # Load data
        self.repository.load_data(self.test_file)
        data = self.repository.get_clean_data()
        
        # Run Customer Analysis
        analyzer = CustomerAnalysis()
        result = analyzer.analyze(data)
        
        # Verify customer results
        self.assertIsNotNone(result)
        self.assertIn('total_customers', result)
        self.assertIn('total_transactions', result)
        self.assertIn('segments', result)
        
        # Check that customers exist
        self.assertTrue(result['total_customers'] > 0)
    
    def test_product_analysis_pipeline(self):
        """
        Test product analysis pipeline
        Verifies product analysis works with repository data
        """
        # Load data
        self.repository.load_data(self.test_file)
        data = self.repository.get_clean_data()
        
        # Run Product Analysis
        analyzer = ProductAnalysis()
        result = analyzer.analyze(data)
        
        # Verify product results
        self.assertIsNotNone(result)
        self.assertIn('top_performers', result)
        self.assertIn('total_products', result)
        self.assertIn('total_sales', result)
        
        # Check that products exist
        self.assertTrue(result['total_products'] > 0)
    
    def test_report_generation_pipeline(self):
        """
        Test report generation pipeline
        Verifies reports can be generated from analysis results
        """
        # Load data and run analysis
        self.repository.load_data(self.test_file)
        data = self.repository.get_clean_data()
        
        analyzer = BestsellerAnalysis()
        results = {'bestseller': analyzer.analyze(data)}
        
        # Generate report
        generator = ReportGenerator()
        
        # Test each format
        formats = generator.get_available_formats()
        for fmt in formats:
            report = generator.generate(results, fmt)
            self.assertIsNotNone(report)
            self.assertTrue(len(report) > 0)
    
    def test_end_to_end_workflow(self):
        """
        Test complete end-to-end workflow
        Verifies the entire system works together
        """
        # Step 1: Load data
        success = self.repository.load_data(self.test_file)
        self.assertTrue(success)
        
        # Step 2: Get summary
        summary = self.repository.get_summary()
        self.assertIsNotNone(summary)
        self.assertIn('total_records', summary)
        
        # Step 3: Run all analyses
        data = self.repository.get_clean_data()
        
        analyzers = [
            ('bestseller', BestsellerAnalysis()),
            ('regional', RegionalAnalysis()),
            ('customer', CustomerAnalysis()),
            ('product', ProductAnalysis())
        ]
        
        results = {}
        for name, analyzer in analyzers:
            results[name] = analyzer.analyze(data)
            self.assertIsNotNone(results[name])
        
        # Step 4: Generate report
        generator = ReportGenerator()
        report = generator.generate(results, 'text')
        self.assertIsNotNone(report)
        self.assertTrue(len(report) > 0)
        
        # Step 5: Save report
        filepath = generator.save(results, 'text')
        self.assertIsNotNone(filepath)
        self.assertTrue(os.path.exists(filepath))
        
        # Clean up
        if os.path.exists(filepath):
            os.unlink(filepath)
    
    def test_data_consistency_through_pipeline(self):
        """
        Test data consistency through the entire pipeline
        Verifies data is not corrupted during processing
        """
        # Load data
        self.repository.load_data(self.test_file)
        
        # Get raw and clean data
        raw_data = self.repository.get_data()
        clean_data = self.repository.get_clean_data()
        
        # Check record count consistency
        self.assertEqual(len(raw_data), len(clean_data))
        
        # Check essential columns exist in both
        essential_cols = ['Transaction ID', 'ProductName', 'TotalPrice', 'Region']
        for col in essential_cols:
            self.assertIn(col, raw_data.columns)
            self.assertIn(col, clean_data.columns)
        
        # Check that derived columns were added
        derived_cols = ['Month', 'Year', 'Quarter', 'DayOfWeek', 'AvgPricePerUnit']
        for col in derived_cols:
            self.assertIn(col, clean_data.columns)
    
    def test_error_handling_pipeline(self):
        """
        Test error handling in the pipeline
        Verifies system handles errors gracefully
        """
        # Test with invalid file
        result = self.repository.load_data("nonexistent_file.csv")
        self.assertFalse(result)
        
        # Test with empty file
        import tempfile
        empty_file = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False)
        empty_file.write("")
        empty_file.close()
        
        result = self.repository.load_data(empty_file.name)
        self.assertFalse(result)
        
        os.unlink(empty_file.name)
    
    def test_performance_pipeline(self):
        """
        Test performance of the pipeline
        Verifies system handles reasonable data volumes
        """
        import time
        
        start_time = time.time()
        
        # Load data
        self.repository.load_data(self.test_file)
        
        # Get clean data
        data = self.repository.get_clean_data()
        
        # Run analysis
        analyzer = BestsellerAnalysis()
        result = analyzer.analyze(data)
        
        end_time = time.time()
        duration = end_time - start_time
        
        # Should complete in reasonable time
        self.assertLess(duration, 10.0)
        self.assertIsNotNone(result)


if __name__ == "__main__":
    unittest.main()