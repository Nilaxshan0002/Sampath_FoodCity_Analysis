# Reports package
# This file serves as the main initialization module for the reports package

# Import core report classes from their respective modules
from .report_generator import ReportGenerator   # Main report generator class that orchestrates report creation
from .text_report import TextReport             # Report formatter for plain text output
from .json_report import JSONReport             # Report formatter for JSON format output
from .html_report import HTMLReport             # Report formatter for HTML format output

# __all__ defines the public interface of this package
# It specifies which symbols are exported when someone uses "from reports import *"
__all__ = [
    'ReportGenerator',   # Export ReportGenerator class for generating reports
    'TextReport',        # Export TextReport class for text format reports
    'JSONReport',        # Export JSONReport class for JSON format reports
    'HTMLReport'         # Export HTMLReport class for HTML format reports
]