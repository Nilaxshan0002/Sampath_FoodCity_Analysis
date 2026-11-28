"""
Customer model - Represents a customer
This module defines the Customer class for tracking customer behavior and metrics
"""

from typing import List, Dict

class Customer:
    """
    Customer model class
    Represents a customer and tracks their purchase history and metrics
    """
    
    def __init__(self, customer_id: int):
        """
        Initialize a new Customer instance
        
        Args:
            customer_id: Unique identifier for the customer
        """
        self.customer_id = customer_id              # Unique customer identifier
        self.total_spent = 0                        # Total amount spent by this customer
        self.transaction_count = 0                  # Number of transactions made by this customer
        self.products_purchased = set()             # Set of unique product names purchased
        self.regions = set()                        # Set of unique regions where customer made purchases
    
    def add_transaction(self, total_price: float, product_name: str, region: str):
        """
        Add transaction data to customer record
        Updates customer metrics based on a new transaction
        
        Args:
            total_price: Total price of the transaction
            product_name: Name of the product purchased
            region: Region where the purchase was made
        """
        self.total_spent += total_price              # Add to total spending
        self.transaction_count += 1                  # Increment transaction count
        self.products_purchased.add(product_name)    # Add product to set of purchased products
        self.regions.add(region)                     # Add region to set of purchase regions
    
    def get_average_transaction(self) -> float:
        """
        Get average transaction value for this customer
        
        Returns:
            Average transaction value, or 0 if no transactions
        """
        # Calculate average by dividing total spent by number of transactions
        if self.transaction_count > 0:
            return self.total_spent / self.transaction_count
        return 0  # Return 0 if no transactions to avoid division by zero
    
    def get_unique_products(self) -> int:
        """
        Get number of unique products purchased by this customer
        
        Returns:
            Count of unique products purchased
        """
        return len(self.products_purchased)  # Return size of products_purchased set
    
    def to_dict(self) -> dict:
        """
        Convert customer data to dictionary format
        
        Returns:
            Dictionary containing all customer metrics
        """
        return {
            'customer_id': self.customer_id,                    # Customer ID
            'total_spent': self.total_spent,                    # Total amount spent
            'transaction_count': self.transaction_count,        # Total number of transactions
            'avg_transaction': self.get_average_transaction(),  # Average transaction value
            'unique_products': self.get_unique_products(),      # Number of unique products
            'regions': list(self.regions)                       # List of regions (converted from set)
        }