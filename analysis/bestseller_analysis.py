"""
Bestseller analysis implementation
This module provides functionality for analyzing top-selling products
"""

import pandas as pd
from typing import Dict, Any
from .strategies import BestsellerAnalysis

class BestsellerAnalyzer:
    """Bestseller analyzer class that handles all bestseller-related analysis"""
    
    def __init__(self):
        """Initialize the analyzer with the BestsellerAnalysis strategy"""
        self.strategy = BestsellerAnalysis()
    
    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Run bestseller analysis using the strategy pattern
        
        Args:
            data: DataFrame containing sales data
            
        Returns:
            Dictionary containing analysis results
        """
        return self.strategy.analyze(data)
    
    def get_top_products(self, data: pd.DataFrame, n: int = 10) -> pd.DataFrame:
        """
        Get top N products by total sales revenue
        
        Args:
            data: DataFrame containing sales data with ProductName and TotalPrice columns
            n: Number of top products to return (default: 10)
            
        Returns:
            DataFrame with top N products and their total sales, sorted descending
        """
        # Check if data is None or empty, return empty DataFrame if so
        if data is None or data.empty:
            return pd.DataFrame()
        
        # Group by product name and sum total price to get total sales per product
        product_sales = data.groupby('ProductName')['TotalPrice'].sum()
        
        # Get the n largest values and reset index to convert Series to DataFrame
        return product_sales.nlargest(n).reset_index()