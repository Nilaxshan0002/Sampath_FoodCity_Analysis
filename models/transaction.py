"""
Transaction model - Represents a single sales transaction
This module defines the Transaction class for representing individual sales records
"""

from datetime import datetime
from typing import Optional

class Transaction:
    """
    Transaction model class
    Represents a single sales transaction with all relevant attributes
    """
    
    def __init__(
        self,
        transaction_id: int,
        customer_id: int,
        product_id: int,
        product_name: str,
        quantity: int,
        price_per_unit: float,
        date: datetime,
        total_price: float,
        region: str
    ):
        """
        Initialize a new Transaction instance
        
        Args:
            transaction_id: Unique identifier for the transaction
            customer_id: Unique identifier for the customer
            product_id: Unique identifier for the product
            product_name: Name of the product purchased
            quantity: Number of units purchased
            price_per_unit: Price per unit of the product
            date: Date and time of the transaction
            total_price: Total price of the transaction (quantity * price_per_unit)
            region: Geographic region where the sale occurred
        """
        self.transaction_id = transaction_id      # Unique transaction identifier
        self.customer_id = customer_id            # Customer who made the purchase
        self.product_id = product_id              # Product that was purchased
        self.product_name = product_name          # Name of the purchased product
        self.quantity = quantity                  # Number of units purchased
        self.price_per_unit = price_per_unit      # Price per unit
        self.date = date                          # Transaction date and time
        self.total_price = total_price            # Total transaction amount
        self.region = region                      # Region where sale occurred
    
    @classmethod
    def from_dict(cls, data: dict):
        """
        Create Transaction instance from dictionary data
        Factory method for constructing a Transaction from a dictionary
        
        Args:
            data: Dictionary containing transaction data with keys matching CSV columns
            
        Returns:
            Transaction instance populated with data from the dictionary
        """
        return cls(
            transaction_id=data.get('Transaction ID'),  # Get transaction ID from dict
            customer_id=data.get('CustomerID'),         # Get customer ID from dict
            product_id=data.get('ProductID'),           # Get product ID from dict
            product_name=data.get('ProductName'),       # Get product name from dict
            quantity=data.get('Quantity'),              # Get quantity from dict
            price_per_unit=data.get('PriceperUnit'),    # Get price per unit from dict
            date=pd.to_datetime(data.get('Date')),      # Convert date string to datetime
            total_price=data.get('TotalPrice'),         # Get total price from dict
            region=data.get('Region')                   # Get region from dict
        )
    
    def to_dict(self) -> dict:
        """
        Convert transaction data to dictionary format
        Inverse of from_dict method - converts object back to dictionary
        
        Returns:
            Dictionary containing all transaction attributes
        """
        return {
            'Transaction ID': self.transaction_id,      # Transaction ID
            'CustomerID': self.customer_id,             # Customer ID
            'ProductID': self.product_id,               # Product ID
            'ProductName': self.product_name,           # Product name
            'Quantity': self.quantity,                  # Quantity purchased
            'PriceperUnit': self.price_per_unit,        # Price per unit
            'Date': self.date,                          # Transaction date
            'TotalPrice': self.total_price,             # Total price
            'Region': self.region                       # Geographic region
        }
    
    def get_total(self) -> float:
        """
        Get transaction total
        
        Returns:
            Total price of the transaction
        """
        return self.total_price
    
    def get_quantity(self) -> int:
        """
        Get quantity purchased
        
        Returns:
            Number of units purchased in this transaction
        """
        return self.quantity