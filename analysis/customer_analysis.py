"""
Customer analysis implementation
This module provides functionality for analyzing customer behavior and spending patterns
"""

import pandas as pd
from typing import Dict, Any
from .strategies import CustomerAnalysis

class CustomerAnalyzer:
    """Customer analyzer class that handles all customer-related analysis"""
    
    def __init__(self):
        """Initialize the analyzer with the CustomerAnalysis strategy"""
        self.strategy = CustomerAnalysis()
    
    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Run customer analysis using the strategy pattern
        
        Args:
            data: DataFrame containing sales/customer data
            
        Returns:
            Dictionary containing customer analysis results
        """
        return self.strategy.analyze(data)
    
    def get_top_customers(self, data: pd.DataFrame, n: int = 10) -> pd.DataFrame:
        """
        Get top N customers by total spending
        
        Args:
            data: DataFrame containing sales data with CustomerID and TotalPrice columns
            n: Number of top customers to return (default: 10)
            
        Returns:
            DataFrame with top N customers and their total spending, sorted descending
        """
        # Check if data is None or empty, return empty DataFrame if so
        if data is None or data.empty:
            return pd.DataFrame()
        
        # Group by customer ID and sum total price to get total spending per customer
        customer_spending = data.groupby('CustomerID')['TotalPrice'].sum()
        
        # Get the n largest values and reset index to convert Series to DataFrame
        return customer_spending.nlargest(n).reset_index()