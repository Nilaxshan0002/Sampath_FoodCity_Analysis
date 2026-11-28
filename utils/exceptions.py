"""
Custom exceptions
This module defines custom exception classes for the application to provide
more specific and meaningful error handling
"""

class DataLoadError(Exception):
    """
    Exception raised when data loading fails
    Used for errors related to reading files, parsing data, or loading from sources
    """
    pass


class DataValidationError(Exception):
    """
    Exception raised when data validation fails
    Used when data doesn't meet required schema, type, or business rule constraints
    """
    pass


class AnalysisError(Exception):
    """
    Exception raised when analysis fails
    Used for errors during the execution of analysis strategies
    """
    pass


class ReportGenerationError(Exception):
    """
    Exception raised when report generation fails
    Used for errors when creating or formatting reports
    """
    pass