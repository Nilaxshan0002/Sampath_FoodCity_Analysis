"""
Text report formatter
This module provides plain text formatting capabilities for generating console-friendly reports
"""

from typing import Dict, Any
from datetime import datetime

class TextReport:
    """
    Generate text format reports
    Creates plain text reports with simple formatting suitable for console output
    """
    
    def format(self, results: Dict[str, Any]) -> str:
        """
        Format results as plain text
        
        Args:
            results: Dictionary containing analysis results from different analyzers
            
        Returns:
            String containing the formatted text report
        """
        # Initialize list to collect all lines of the report
        lines = []
        
        # Header section with title and timestamp
        lines.append("=" * 80)  # Top border
        lines.append("  SAMPATH FOOD CITY - SALES ANALYSIS REPORT")  # Report title
        lines.append("=" * 80)
        lines.append(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")  # Generation timestamp
        lines.append("=" * 80)
        lines.append("")  # Empty line for spacing
        
        # Loop through each analysis type and format its results
        for name, result in results.items():
            lines.append(f"\n📊 {name.upper()} ANALYSIS")  # Section header
            lines.append("-" * 40)  # Section separator
            
            # Check if there was an error in the analysis
            if 'error' in result:
                lines.append(f"Error: {result['error']}")
                continue  # Skip to next analysis
            
            # Display summary if available
            if 'summary' in result:
                lines.append(f"Summary: {result['summary']}")
            
            # Handle Bestseller Analysis - top products list
            if 'top_products' in result:
                lines.append("\nTop Products:")
                # Iterate through top products with rank
                for idx, (product, data) in enumerate(result['top_products'].items(), 1):
                    if isinstance(data, dict):
                        total = data.get('sum', 0)  # Get total sales from product data
                        lines.append(f"  {idx}. {product}: ${total:,.2f}")
            
            # Handle Regional Analysis - regional performance list
            elif 'regional_data' in result:
                lines.append("\nRegional Performance:")
                for region, data in result['regional_data'].items():
                    if isinstance(data, dict):
                        total = data.get('total_sales', 0)  # Get total sales for region
                        share = data.get('market_share', 0)  # Get market share percentage
                        lines.append(f"  {region}: ${total:,.2f} ({share:.1f}%)")
            
            # Handle Customer Analysis - customer segments list
            elif 'segments' in result:
                lines.append("\nCustomer Segments:")
                for segment, data in result['segments'].items():
                    if isinstance(data, dict):
                        count = data.get('count', 0)  # Number of customers in segment
                        total = data.get('sum', 0)    # Total spending in segment
                        avg = data.get('mean', 0)     # Average spending in segment
                        lines.append(f"  {segment}: {count} customers, ${total:,.2f} total, ${avg:,.2f} avg")
        
        # Footer section
        lines.append("\n" + "=" * 80)  # Bottom border
        lines.append("  End of Report")  # Report end marker
        lines.append("=" * 80)
        
        # Join all lines with newline characters and return
        return "\n".join(lines)