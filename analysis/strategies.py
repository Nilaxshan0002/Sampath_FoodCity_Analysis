"""
Analysis strategies - Strategy Pattern Implementation
Contains all analysis strategies and factory pattern for creation
This module defines the core strategy pattern for different types of data analysis
"""

from abc import ABC, abstractmethod
import pandas as pd
from typing import Dict, Any, List, Optional


class AnalysisStrategy(ABC):
    """
    Abstract base class for all analysis strategies
    Defines the interface that all concrete strategies must implement
    """
    
    @abstractmethod
    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Perform analysis on data
        
        Args:
            data: DataFrame containing the data to analyze
            
        Returns:
            Dictionary containing analysis results
        """
        pass
    
    @abstractmethod
    def get_name(self) -> str:
        """
        Get analysis name
        
        Returns:
            String identifier for the analysis type
        """
        pass
    
    @abstractmethod
    def get_description(self) -> str:
        """
        Get analysis description
        
        Returns:
            Human-readable description of what the analysis does
        """
        pass


class BestsellerAnalysis(AnalysisStrategy):
    """Bestseller analysis strategy - identifies top-selling products"""
    
    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Find top selling products and their contribution to total sales
        
        Args:
            data: DataFrame with ProductName and TotalPrice columns
            
        Returns:
            Dictionary with top products, their metrics, and contribution analysis
        """
        # ✅ FIX: Check if ProductName column exists
        if 'ProductName' not in data.columns:
            return {
                'name': self.get_name(),
                'description': self.get_description(),
                'error': 'ProductName column not found',
                'summary': 'Analysis could not be performed'
            }
        
        try:
            # Group by product and calculate aggregate metrics
            product_sales = data.groupby('ProductName')['TotalPrice'].agg(['sum', 'mean', 'count'])
            
            # Sort by total sales in descending order to find bestsellers
            product_sales = product_sales.sort_values('sum', ascending=False)
            
            # Extract top 10 products
            top_10 = product_sales.head(10)
            top_product = top_10.index[0] if not top_10.empty else None
            
            # Calculate total sales and top 10 contribution percentage
            total_sales = product_sales['sum'].sum()
            top_10_contribution = (top_10['sum'].sum() / total_sales * 100) if total_sales > 0 else 0
            
            return {
                'name': self.get_name(),
                'description': self.get_description(),
                'top_products': top_10.to_dict('index'),
                'top_product': top_product,
                'total_products': len(product_sales),
                'top_10_contribution': round(top_10_contribution, 2),
                'summary': f"Top product: {top_product} with {top_10.iloc[0]['sum'] if not top_10.empty else 0:.2f} in sales"
            }
        except Exception as e:
            return {
                'name': self.get_name(),
                'description': self.get_description(),
                'error': str(e),
                'summary': f"Analysis failed: {str(e)}"
            }
    
    def get_name(self) -> str:
        return "bestseller"
    
    def get_description(self) -> str:
        return "Identifies top-selling products and their contribution to total sales"


class RegionalAnalysis(AnalysisStrategy):
    """Regional analysis strategy - analyzes sales performance by region"""
    
    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Analyze sales by region with market share calculations
        
        Args:
            data: DataFrame with Region, TotalPrice, and Quantity columns
            
        Returns:
            Dictionary with regional performance metrics and rankings
        """
        # ✅ FIX: Check if Region column exists
        if 'Region' not in data.columns:
            return {
                'name': self.get_name(),
                'description': self.get_description(),
                'error': 'Region column not found',
                'summary': 'Analysis could not be performed'
            }
        
        try:
            # Group by region and calculate aggregate metrics
            regional = data.groupby('Region').agg({
                'TotalPrice': ['sum', 'mean', 'count'],
                'Quantity': 'sum'
            }).round(2)
            
            # Rename columns for clarity
            regional.columns = ['total_sales', 'avg_sales', 'transaction_count', 'total_quantity']
            
            # Sort regions by total sales descending
            regional = regional.sort_values('total_sales', ascending=False)
            
            # Calculate market share percentage for each region
            total_sales = regional['total_sales'].sum()
            regional['market_share'] = (regional['total_sales'] / total_sales * 100).round(2) if total_sales > 0 else 0
            
            return {
                'name': self.get_name(),
                'description': self.get_description(),
                'regional_data': regional.to_dict('index'),
                'best_region': regional.index[0] if not regional.empty else None,
                'worst_region': regional.index[-1] if not regional.empty else None,
                'region_count': len(regional),
                'total_sales': total_sales,
                'summary': f"Best region: {regional.index[0] if not regional.empty else 'N/A'}"
            }
        except Exception as e:
            return {
                'name': self.get_name(),
                'description': self.get_description(),
                'error': str(e),
                'summary': f"Analysis failed: {str(e)}"
            }
    
    def get_name(self) -> str:
        return "regional"
    
    def get_description(self) -> str:
        return "Analyzes sales performance across different regions"


class CustomerAnalysis(AnalysisStrategy):
    """Customer behavior analysis strategy - analyzes customer buying patterns"""
    
    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Analyze customer behavior and segment customers by spending
        
        Args:
            data: DataFrame with CustomerID, TotalPrice, and Transaction ID columns
            
        Returns:
            Dictionary with customer metrics and segment analysis
        """
        # ✅ FIX: Check if required columns exist
        if 'CustomerID' not in data.columns:
            return {
                'name': self.get_name(),
                'description': self.get_description(),
                'error': 'CustomerID column not found',
                'summary': 'Analysis could not be performed'
            }
        
        try:
            # Calculate total spending per customer
            total_spent = data.groupby('CustomerID')['TotalPrice'].sum().round(2)
            avg_transaction = data.groupby('CustomerID')['TotalPrice'].mean().round(2)
            
            # Count transactions using Transaction ID column
            if 'Transaction ID' in data.columns:
                transaction_count = data.groupby('CustomerID')['Transaction ID'].count()
            else:
                # Fallback to using any column for counting
                transaction_count = data.groupby('CustomerID').size()
            
            # Combine into a single DataFrame
            customer_spending = pd.DataFrame({
                'total_spent': total_spent,
                'avg_transaction': avg_transaction,
                'transaction_count': transaction_count
            })
            
            # Add transactions column (same as count)
            customer_spending['transactions'] = customer_spending['transaction_count']
            
            # Segment customers based on total spending (Low, Medium, High, VIP)
            customer_spending['segment'] = pd.cut(
                customer_spending['total_spent'],
                bins=[0, 100, 500, 2000, float('inf')],
                labels=['Low', 'Medium', 'High', 'VIP']
            )
            
            # Aggregate summary by segment
            segment_summary = customer_spending.groupby('segment').agg({
                'total_spent': ['count', 'sum', 'mean']
            }).round(2)
            
            return {
                'name': self.get_name(),
                'description': self.get_description(),
                'total_customers': len(customer_spending),
                'total_transactions': len(data),
                'avg_spent': data['TotalPrice'].mean() if 'TotalPrice' in data.columns else 0,
                'segments': segment_summary.to_dict('index'),
                'summary': f"Analyzed {len(customer_spending)} customers across {len(data)} transactions"
            }
            
        except Exception as e:
            return {
                'name': self.get_name(),
                'description': self.get_description(),
                'error': str(e),
                'summary': f"Analysis failed: {str(e)}"
            }
    
    def get_name(self) -> str:
        return "customer"
    
    def get_description(self) -> str:
        return "Analyzes customer buying patterns and spending behavior"


class ProductAnalysis(AnalysisStrategy):
    """Product performance analysis strategy - analyzes product sales metrics"""
    
    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Analyze product performance across multiple metrics
        
        Args:
            data: DataFrame with ProductName, TotalPrice, and Quantity columns
            
        Returns:
            Dictionary with product performance metrics and rankings
        """
        # ✅ FIX: Check if ProductName column exists
        if 'ProductName' not in data.columns:
            return {
                'name': self.get_name(),
                'description': self.get_description(),
                'error': 'ProductName column not found',
                'summary': 'Analysis could not be performed'
            }
        
        try:
            # Group by product and calculate performance metrics
            product_performance = data.groupby('ProductName').agg({
                'TotalPrice': ['sum', 'mean', 'count'],
                'Quantity': 'sum'
            }).round(2)
            
            # Rename columns for clarity
            product_performance.columns = ['total_sales', 'avg_sale', 'transaction_count', 'total_quantity']
            
            # Sort by total sales descending to identify top performers
            product_performance = product_performance.sort_values('total_sales', ascending=False)
            
            return {
                'name': self.get_name(),
                'description': self.get_description(),
                'top_performers': product_performance.head(10).to_dict('index'),
                'total_products': len(product_performance),
                'total_sales': product_performance['total_sales'].sum(),
                'summary': f"Analyzed {len(product_performance)} products"
            }
        except Exception as e:
            return {
                'name': self.get_name(),
                'description': self.get_description(),
                'error': str(e),
                'summary': f"Analysis failed: {str(e)}"
            }
    
    def get_name(self) -> str:
        return "product"
    
    def get_description(self) -> str:
        return "Analyzes product sales performance and trends"


# ============================================
# FACTORY PATTERN IMPLEMENTATION
# ============================================

class AnalysisStrategyFactory:
    """
    Factory pattern for creating analysis strategies
    Centralizes object creation for strategies
    Follows Open/Closed Principle - Open for extension, closed for modification
    """
    
    _strategies = {
        'bestseller': BestsellerAnalysis,
        'regional': RegionalAnalysis,
        'customer': CustomerAnalysis,
        'product': ProductAnalysis
    }
    
    @classmethod
    def create(cls, strategy_type: str) -> AnalysisStrategy:
        """
        Create an analysis strategy by type
        
        Args:
            strategy_type: Type of strategy ('bestseller', 'regional', 'customer', 'product')
            
        Returns:
            AnalysisStrategy instance
            
        Raises:
            ValueError: If strategy type is unknown
        """
        strategy_class = cls._strategies.get(strategy_type.lower())
        
        if not strategy_class:
            available = ', '.join(cls.get_available_types())
            raise ValueError(f"Unknown strategy type: '{strategy_type}'. Available: {available}")
        
        return strategy_class()
    
    @classmethod
    def get_available_types(cls) -> List[str]:
        """Get list of available strategy types"""
        return list(cls._strategies.keys())
    
    @classmethod
    def get_strategy_descriptions(cls) -> Dict[str, str]:
        """Get descriptions for all strategies"""
        descriptions = {}
        for name, strategy_class in cls._strategies.items():
            strategy = strategy_class()
            descriptions[name] = strategy.get_description()
        return descriptions
    
    @classmethod
    def get_strategy_info(cls) -> Dict[str, Dict[str, str]]:
        """Get detailed info for all strategies"""
        info = {}
        for name, strategy_class in cls._strategies.items():
            strategy = strategy_class()
            info[name] = {
                'name': strategy.get_name(),
                'description': strategy.get_description()
            }
        return info
    
    @classmethod
    def register_strategy(cls, name: str, strategy_class: type) -> None:
        """
        Register a new strategy type (Open for extension)
        
        Args:
            name: Strategy name
            strategy_class: Strategy class (must inherit from AnalysisStrategy)
            
        Raises:
            ValueError: If strategy_class doesn't inherit from AnalysisStrategy
        """
        if not issubclass(strategy_class, AnalysisStrategy):
            raise ValueError(f"{strategy_class.__name__} must inherit from AnalysisStrategy")
        
        cls._strategies[name.lower()] = strategy_class


# ============================================
# USAGE EXAMPLE
# ============================================

def demo_factory():
    """Demonstrate factory pattern usage"""
    print("=" * 60)
    print("  ANALYSIS STRATEGY FACTORY DEMO")
    print("=" * 60)
    
    print("\n📋 Available Strategies:")
    for name in AnalysisStrategyFactory.get_available_types():
        info = AnalysisStrategyFactory.get_strategy_info()[name]
        print(f"   • {name}: {info['description']}")
    
    print("\n🔍 Creating Strategies:")
    for strategy_type in ['bestseller', 'regional', 'customer', 'product']:
        strategy = AnalysisStrategyFactory.create(strategy_type)
        print(f"   ✓ Created: {strategy.get_name()} - {strategy.get_description()}")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    demo_factory()