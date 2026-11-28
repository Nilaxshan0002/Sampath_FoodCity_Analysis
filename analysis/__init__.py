# Analysis package
# This file serves as the main initialization module for the analysis package

# Import core strategy abstract class and specific analysis strategy implementations
from .strategies import AnalysisStrategy, BestsellerAnalysis, RegionalAnalysis, CustomerAnalysis, ProductAnalysis

# Import concrete analyzer classes for each analysis type
from .bestseller_analysis import BestsellerAnalyzer
from .regional_analysis import RegionalAnalyzer
from .customer_analysis import CustomerAnalyzer
from .product_analysis import ProductAnalyzer

# __all__ defines the public interface of this package
# It specifies which symbols are exported when someone uses "from analysis import *"
__all__ = [
    'AnalysisStrategy',          # Abstract base class defining the analysis strategy interface
    'BestsellerAnalysis',        # Strategy class for bestseller analysis
    'RegionalAnalysis',          # Strategy class for regional analysis
    'CustomerAnalysis',          # Strategy class for customer analysis
    'ProductAnalysis',           # Strategy class for product analysis
    'BestsellerAnalyzer',        # Concrete analyzer implementation for bestseller data
    'RegionalAnalyzer',          # Concrete analyzer implementation for regional data
    'CustomerAnalyzer',          # Concrete analyzer implementation for customer data
    'ProductAnalyzer'            # Concrete analyzer implementation for product data
]