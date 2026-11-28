"""
Product model - Represents a product
This module defines the Product class for tracking product performance and metrics
"""

from typing import List, Dict

class Product:
    """
    Product model class
    Represents a product and tracks its sales performance and metrics
    """
    
    def __init__(self, product_id: int, name: str, price: float):
        """
        Initialize a new Product instance
        
        Args:
            product_id: Unique identifier for the product
            name: Name of the product
            price: Unit price of the product
        """
        self.product_id = product_id          # Unique product identifier
        self.name = name                      # Product name
        self.price = price                    # Unit price of the product
        self.total_sales = 0                  # Total revenue from this product
        self.total_quantity = 0               # Total quantity sold of this product
        self.transaction_count = 0            # Number of transactions involving this product
    
    def add_transaction(self, quantity: int, total_price: float):
        """
        Add transaction data to product record
        Updates product metrics based on a new transaction
        
        Args:
            quantity: Quantity of the product sold
            total_price: Total price of the transaction for this product
        """
        self.total_quantity += quantity        # Add to total quantity sold
        self.total_sales += total_price        # Add to total sales revenue
        self.transaction_count += 1            # Increment transaction count
    
    def get_average_price(self) -> float:
        """
        Get average price per unit for this product
        
        Returns:
            Average price per unit, or 0 if no quantity sold
        """
        # Calculate average by dividing total sales by total quantity
        if self.total_quantity > 0:
            return self.total_sales / self.total_quantity
        return 0  # Return 0 if no quantity sold to avoid division by zero
    
    def to_dict(self) -> dict:
        """
        Convert product data to dictionary format
        
        Returns:
            Dictionary containing all product metrics
        """
        return {
            'product_id': self.product_id,              # Product ID
            'name': self.name,                          # Product name
            'price': self.price,                        # Unit price
            'total_sales': self.total_sales,            # Total revenue
            'total_quantity': self.total_quantity,      # Total quantity sold
            'transaction_count': self.transaction_count, # Number of transactions
            'avg_price': self.get_average_price()       # Average price per unit
        }