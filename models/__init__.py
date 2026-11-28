# Models package
# This file serves as the main initialization module for the models package

# Import core model classes from their respective modules
from .transaction import Transaction   # Transaction model class representing sales transactions
from .product import Product           # Product model class representing product information
from .customer import Customer         # Customer model class representing customer information

# __all__ defines the public interface of this package
# It specifies which symbols are exported when someone uses "from models import *"
__all__ = [
    'Transaction',   # Export Transaction class for working with transaction data
    'Product',       # Export Product class for working with product data
    'Customer'       # Export Customer class for working with customer data
]