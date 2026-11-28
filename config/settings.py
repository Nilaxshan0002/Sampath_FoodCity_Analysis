"""
Configuration settings for the application
This module contains all configuration constants and settings used throughout the application
"""

class Config:
    """
    Application configuration class
    Contains all static configuration values and settings
    """
    
    # ============================================
    # Application info - Basic application metadata
    # ============================================
    APP_NAME = "Sampath Food City Sales Analysis"  # Name of the application
    APP_VERSION = "1.0.0"                          # Current version number
    COMPANY = "Spera Labs (PVT) Ltd"               # Company name
    
    # ============================================
    # Data settings - Configuration for data handling
    # ============================================
    DATA_DIR = "data/"                             # Directory where data files are stored
    
    # Required columns that must be present in the input data
    REQUIRED_COLUMNS = [
        'Transaction ID',   # Unique identifier for each transaction
        'CustomerID',       # Unique identifier for each customer
        'ProductID',        # Unique identifier for each product
        'ProductName',      # Name/description of the product
        'Quantity',         # Number of units purchased
        'PriceperUnit',     # Price per unit of the product
        'Date',             # Transaction date
        'TotalPrice',       # Total price for the transaction (Quantity * PriceperUnit)
        'Region'            # Geographic region where the sale occurred
    ]
    
    # Column mapping for internal use (converts display names to internal variable names)
    # This allows the code to work with standardized column names internally
    COLUMN_MAPPING = {
        'Transaction ID': 'transaction_id',    # Map display name to internal name
        'CustomerID': 'customer_id',           # Map display name to internal name
        'ProductID': 'product_id',             # Map display name to internal name
        'ProductName': 'product_name',         # Map display name to internal name
        'Quantity': 'quantity',                # Map display name to internal name
        'PriceperUnit': 'price_per_unit',      # Map display name to internal name
        'Date': 'date',                        # Map display name to internal name
        'TotalPrice': 'total_price',           # Map display name to internal name
        'Region': 'region'                     # Map display name to internal name
    }
    
    # ============================================
    # Validation settings - Valid values for data validation
    # ============================================
    # List of valid regions that the system recognizes
    VALID_REGIONS = ['Colombo', 'Kalutara', 'Galle', 'Matara']
    
    # ============================================
    # Report settings - Configuration for report generation
    # ============================================
    REPORT_DIR = "reports/"                      # Directory where reports will be saved
    
    # Supported output formats for generating reports
    SUPPORTED_REPORT_FORMATS = ['text', 'json', 'html']
    
    # ============================================
    # Analysis settings - Available analysis types
    # ============================================
    ANALYSIS_TYPES = ['bestseller', 'regional', 'customer', 'product']
    
    # ============================================
    # Logging settings - Configuration for application logging
    # ============================================
    LOG_FILE = "application.log"                 # Name of the log file
    LOG_LEVEL = "INFO"                           # Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)


# Create a global instance of the Config class
# This allows other modules to import config and access settings directly
config = Config()