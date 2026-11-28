"""
Product analysis implementation
This module provides functionality for analyzing product performance and trends
"""

import pandas as pd
from typing import Dict, Any
from .strategies import ProductAnalysis

class ProductAnalyzer:
    """Product analyzer class that handles all product-related analysis"""
    
    def __init__(self):
        """Initialize the analyzer with the ProductAnalysis strategy"""
        self.strategy = ProductAnalysis()
    
    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Run product analysis using the strategy pattern
        
        Args:
            data: DataFrame containing product/sales data
            
        Returns:
            Dictionary containing product analysis results
        """
        return self.strategy.analyze(data)
    
    def get_product_trends(self, data: pd.DataFrame, product: str) -> Dict:
        """
        Get trends and metrics for a specific product
        
        Args:
            data: DataFrame containing sales data with ProductName, TotalPrice, 
                  PriceperUnit, and Quantity columns
            product: Name of the product to analyze
            
        Returns:
            Dictionary containing product metrics including total sales, 
            average price, total quantity, and transaction count
        """
        # Check if data is None or empty, return empty dictionary if so
        if data is None or data.empty:
            return {}
        
        # Filter data to only include rows for the specified product
        product_data = data[data['ProductName'] == product]
        
        # Return a dictionary with key metrics for the product
        return {
            'product': product,                                      # Product name
            'total_sales': product_data['TotalPrice'].sum(),        # Total revenue from this product
            'avg_price': product_data['PriceperUnit'].mean(),       # Average unit price
            'total_quantity': product_data['Quantity'].sum(),       # Total units sold
            'transaction_count': len(product_data)                  # Number of transactions involving this product
        }