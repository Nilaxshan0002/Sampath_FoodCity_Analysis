"""
Regional analysis implementation
This module provides functionality for analyzing sales performance by region
"""

import pandas as pd
from typing import Dict, Any
from .strategies import RegionalAnalysis

class RegionalAnalyzer:
    """Regional analyzer class that handles all region-related analysis"""
    
    def __init__(self):
        """Initialize the analyzer with the RegionalAnalysis strategy"""
        self.strategy = RegionalAnalysis()
    
    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Run regional analysis using the strategy pattern
        
        Args:
            data: DataFrame containing sales data with region information
            
        Returns:
            Dictionary containing regional analysis results
        """
        return self.strategy.analyze(data)
    
    def get_region_performance(self, data: pd.DataFrame, region: str) -> Dict:
        """
        Get performance metrics for a specific region
        
        Args:
            data: DataFrame containing sales data with Region, TotalPrice, 
                  and ProductName columns
            region: Name of the region to analyze
            
        Returns:
            Dictionary containing region metrics including total sales, 
            average sale value, transaction count, and unique products sold
        """
        # Check if data is None or empty, return empty dictionary if so
        if data is None or data.empty:
            return {}
        
        # Filter data to only include rows for the specified region
        region_data = data[data['Region'] == region]
        
        # Return a dictionary with key metrics for the region
        return {
            'region': region,                                      # Region name
            'total_sales': region_data['TotalPrice'].sum(),        # Total revenue from this region
            'avg_sale': region_data['TotalPrice'].mean(),          # Average transaction value in this region
            'transaction_count': len(region_data),                 # Number of transactions in this region
            'unique_products': region_data['ProductName'].nunique() # Number of unique products sold in this region
        }