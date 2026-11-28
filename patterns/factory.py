"""
Factory Pattern Implementation
Provides centralized object creation for the application
This module implements various factory patterns for creating analysis strategies, reports, data sources, and engines
"""

from typing import Dict, Any, Type, Optional
from abc import ABC, abstractmethod

# Import analysis strategies from the analysis package
from analysis.strategies import (
    AnalysisStrategy,           # Abstract base class for all analysis strategies
    BestsellerAnalysis,         # Concrete strategy for bestseller analysis
    RegionalAnalysis,           # Concrete strategy for regional analysis
    CustomerAnalysis,           # Concrete strategy for customer analysis
    ProductAnalysis             # Concrete strategy for product analysis
)

# Import report generators from the reports package
from reports.text_report import TextReport      # Report generator for text format
from reports.json_report import JSONReport      # Report generator for JSON format
from reports.html_report import HTMLReport      # Report generator for HTML format


class Product(ABC):
    """
    Abstract product interface
    Defines the contract for all products created by factories
    """
    
    @abstractmethod
    def get_name(self) -> str:
        """
        Get product name
        
        Returns:
            String name of the product
        """
        pass
    
    @abstractmethod
    def get_description(self) -> str:
        """
        Get product description
        
        Returns:
            String description of the product
        """
        pass


class AnalysisStrategyFactory:
    """
    Factory for creating analysis strategies
    Follows Factory Pattern - centralizes creation logic for analysis strategies
    
    This factory creates different types of analysis strategies based on the 
    requested strategy type. It encapsulates the creation logic and provides
    a single point of control for strategy instantiation.
    """
    
    # Registry of available strategies - maps strategy type to class
    _strategies = {
        'bestseller': BestsellerAnalysis,   # Bestseller analysis strategy
        'regional': RegionalAnalysis,       # Regional analysis strategy
        'customer': CustomerAnalysis,       # Customer analysis strategy
        'product': ProductAnalysis          # Product analysis strategy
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
        # Get the strategy class from registry (case-insensitive)
        strategy_class = cls._strategies.get(strategy_type.lower())
        
        # Raise error if strategy type not found
        if not strategy_class:
            raise ValueError(f"Unknown strategy type: {strategy_type}")
        
        # Instantiate and return the strategy
        return strategy_class()
    
    @classmethod
    def get_available_types(cls) -> list:
        """
        Get list of available strategy types
        
        Returns:
            List of strategy type names
        """
        return list(cls._strategies.keys())
    
    @classmethod
    def get_strategy_descriptions(cls) -> Dict[str, str]:
        """
        Get descriptions for all strategies
        
        Returns:
            Dictionary mapping strategy names to their descriptions
        """
        descriptions = {}
        for name, strategy_class in cls._strategies.items():
            strategy = strategy_class()  # Instantiate to get description
            descriptions[name] = strategy.get_description()
        return descriptions


class ReportFactory:
    """
    Factory for creating report formatters
    Follows Factory Pattern - centralizes creation logic for reports
    
    This factory creates different types of report formatters based on the
    requested format type.
    """
    
    # Registry of available report types - maps format to class
    _report_types = {
        'text': TextReport,    # Text report formatter
        'json': JSONReport,    # JSON report formatter
        'html': HTMLReport     # HTML report formatter
    }
    
    @classmethod
    def create(cls, format_type: str):
        """
        Create a report formatter by format type
        
        Args:
            format_type: Type of report ('text', 'json', 'html')
            
        Returns:
            Report formatter instance
            
        Raises:
            ValueError: If format type is unknown
        """
        # Get the report class from registry (case-insensitive)
        report_class = cls._report_types.get(format_type.lower())
        
        # Raise error if format type not found
        if not report_class:
            raise ValueError(f"Unknown report format: {format_type}")
        
        # Instantiate and return the report formatter
        return report_class()
    
    @classmethod
    def get_available_formats(cls) -> list:
        """
        Get list of available report formats
        
        Returns:
            List of report format names
        """
        return list(cls._report_types.keys())


class DataSourceFactory:
    """
    Factory for creating data sources
    Follows Factory Pattern - supports multiple data source types
    
    This factory creates data loaders for different data source types
    such as CSV, Excel, and JSON files.
    """
    
    @classmethod
    def create(cls, source_type: str, source_path: str, **kwargs):
        """
        Create a data source by type
        
        Args:
            source_type: Type of data source ('csv', 'excel', 'json')
            source_path: Path to data source
            **kwargs: Additional arguments for specific source types
            
        Returns:
            Data source instance
            
        Raises:
            ValueError: If source type is unknown
            NotImplementedError: If source type is not yet implemented
        """
        # Handle CSV data source
        if source_type.lower() == 'csv':
            from data.data_loader import DataLoader
            return DataLoader(source_path)
        
        # Handle Excel data source
        elif source_type.lower() in ['excel', 'xlsx', 'xls']:
            from data.data_loader import DataLoader
            return DataLoader(source_path)
        
        # Handle JSON data source (not yet implemented)
        elif source_type.lower() == 'json':
            # JSON data source (can be extended in the future)
            raise NotImplementedError("JSON data source not yet implemented")
        
        # Unknown data source type
        else:
            raise ValueError(f"Unsupported data source: {source_type}")
    
    @classmethod
    def get_supported_types(cls) -> list:
        """
        Get list of supported data source types
        
        Returns:
            List of supported data source type names
        """
        return ['csv', 'excel', 'json']


class AnalysisEngineFactory:
    """
    Factory for creating analysis engines
    Creates complete analysis engines with strategies
    
    This factory builds analysis engines that contain all the configured
    analyzers for different analysis types.
    """
    
    @classmethod
    def create_engine(cls, strategies: Optional[list] = None):
        """
        Create an analysis engine with specified strategies
        
        Args:
            strategies: List of strategy types to include
            
        Returns:
            Configured analysis engine (dictionary of analyzers)
        """
        # Import analyzer classes
        from analysis.bestseller_analysis import BestsellerAnalyzer
        from analysis.regional_analysis import RegionalAnalyzer
        from analysis.customer_analysis import CustomerAnalyzer
        from analysis.product_analysis import ProductAnalyzer
        
        # Create all analyzers
        engine = {
            'bestseller': BestsellerAnalyzer(),   # Bestseller analyzer
            'regional': RegionalAnalyzer(),       # Regional analyzer
            'customer': CustomerAnalyzer(),       # Customer analyzer
            'product': ProductAnalyzer()          # Product analyzer
        }
        
        # If specific strategies requested, filter engine
        if strategies:
            return {key: engine[key] for key in strategies if key in engine}
        
        # Return full engine with all analyzers
        return engine
    
    @classmethod
    def create_default_engine(cls):
        """
        Create engine with all default strategies
        
        Returns:
            Engine with all four default analyzers
        """
        return cls.create_engine(['bestseller', 'regional', 'customer', 'product'])


class ObjectFactory:
    """
    General purpose factory for creating various objects
    Demonstrates Factory Pattern flexibility
    
    This factory acts as a facade for all other factories, providing
    a single interface to create objects of different types.
    """
    
    # Registry of available factories
    _factories = {
        'analysis_strategy': AnalysisStrategyFactory,  # Factory for analysis strategies
        'report': ReportFactory,                       # Factory for reports
        'data_source': DataSourceFactory,              # Factory for data sources
        'analysis_engine': AnalysisEngineFactory       # Factory for analysis engines
    }
    
    @classmethod
    def get_factory(cls, factory_type: str):
        """
        Get a specific factory by type
        
        Args:
            factory_type: Type of factory to retrieve
            
        Returns:
            Factory class
            
        Raises:
            ValueError: If factory type is unknown
        """
        # Get the factory class from registry
        factory_class = cls._factories.get(factory_type.lower())
        
        # Raise error if factory not found
        if not factory_class:
            raise ValueError(f"Unknown factory type: {factory_type}")
        
        return factory_class
    
    @classmethod
    def create(cls, factory_type: str, *args, **kwargs):
        """
        Create an object using the appropriate factory
        
        Args:
            factory_type: Type of factory to use
            *args: Arguments to pass to the factory's create method
            **kwargs: Keyword arguments to pass to the factory's create method
            
        Returns:
            Created object
        """
        # Get the appropriate factory
        factory = cls.get_factory(factory_type)
        
        # Delegate creation to the factory
        return factory.create(*args, **kwargs)


# ============================================
# USAGE EXAMPLES
# ============================================

def demo_factory_pattern():
    """Demonstrate Factory Pattern usage with practical examples"""
    
    print("=" * 60)
    print("  FACTORY PATTERN DEMONSTRATION")
    print("=" * 60)
    
    # 1. Create analysis strategy using factory
    print("\n1. Creating Analysis Strategies:")
    strategy_types = AnalysisStrategyFactory.get_available_types()
    for stype in strategy_types:
        strategy = AnalysisStrategyFactory.create(stype)
        print(f"   ✓ Created: {stype} - {strategy.get_description()}")
    
    # 2. Create report using factory
    print("\n2. Creating Report Formatters:")
    report_formats = ReportFactory.get_available_formats()
    for rtype in report_formats:
        report = ReportFactory.create(rtype)
        print(f"   ✓ Created: {rtype} report formatter")
    
    # 3. Create data source using factory
    print("\n3. Creating Data Sources:")
    supported = DataSourceFactory.get_supported_types()
    for stype in supported:
        print(f"   ✓ Supported: {stype}")
    
    # 4. Create complete engine
    print("\n4. Creating Analysis Engine:")
    engine = AnalysisEngineFactory.create_default_engine()
    print(f"   ✓ Created engine with {len(engine)} analyzers")
    print(f"   ✓ Analyzers: {', '.join(engine.keys())}")
    
    # 5. Using Object Factory
    print("\n5. Using General Object Factory:")
    factory = ObjectFactory.get_factory('analysis_strategy')
    strategy = factory.create('bestseller')
    print(f"   ✓ Created: {strategy.get_name()} - {strategy.get_description()}")
    
    print("\n" + "=" * 60)
    print("  Factory Pattern Demo Complete")
    print("=" * 60)


if __name__ == "__main__":
    # Run demo when script is executed directly
    demo_factory_pattern()