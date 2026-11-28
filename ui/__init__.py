"""
User Interface package
Provides command-line interface and menu system for the application
This package handles all user interaction through the command line
"""

from .cli import SalesAnalysisCLI   # Main CLI class for the sales analysis application

# __all__ defines the public interface of this package
# It specifies which symbols are exported when someone uses "from ui import *"
__all__ = [
    'SalesAnalysisCLI'   # Export SalesAnalysisCLI class for command-line interface
]