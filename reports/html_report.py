"""
HTML report formatter
This module provides HTML formatting capabilities for generating styled web reports
"""

from typing import Dict, Any
from datetime import datetime

class HTMLReport:
    """
    Generate HTML format reports
    Creates styled HTML reports with tables and formatting for analysis results
    """
    
    def format(self, results: Dict[str, Any]) -> str:
        """
        Format analysis results as HTML
        
        Args:
            results: Dictionary containing analysis results from different analyzers
            
        Returns:
            HTML string containing the formatted report
        """
        # Start building the HTML document
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Sampath Food City Sales Analysis Report</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; }}
                h1 {{ color: #2c3e50; border-bottom: 3px solid #3498db; }}
                .analysis {{ background: #f8f9fa; padding: 15px; margin: 10px 0; border-radius: 5px; }}
                .summary {{ font-style: italic; color: #7f8c8d; }}
                table {{ border-collapse: collapse; width: 100%; margin: 10px 0; }}
                th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                th {{ background-color: #3498db; color: white; }}
                tr:nth-child(even) {{ background-color: #f2f2f2; }}
                .footer {{ margin-top: 50px; padding-top: 20px; border-top: 1px solid #ddd; text-align: center; }}
            </style>
        </head>
        <body>
            <h1>📊 Sampath Food City Sales Analysis Report</h1>
            <p><strong>Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            <hr>
        """
        
        # Loop through each analysis type and format its results
        for name, result in results.items():
            html += f"<div class='analysis'>"
            html += f"<h2>{name.upper()} Analysis</h2>"
            
            # Check if there was an error in the analysis
            if 'error' in result:
                html += f"<p><strong>Error:</strong> {result['error']}</p>"
            else:
                # Display summary if available
                if 'summary' in result:
                    html += f"<p class='summary'>{result['summary']}</p>"
                
                # Handle Bestseller Analysis - top products table
                if 'top_products' in result:
                    html += "<h3>Top Products</h3><table>"
                    html += "<tr><th>Rank</th><th>Product</th><th>Total Sales</th></tr>"
                    for idx, (product, data) in enumerate(result['top_products'].items(), 1):
                        if isinstance(data, dict):
                            total = data.get('sum', 0)  # Get total sales from product data
                            html += f"<tr><td>{idx}</td><td>{product}</td><td>${total:,.2f}</td></tr>"
                    html += "</table>"
                
                # Handle Regional Analysis - regional performance table
                elif 'regional_data' in result:
                    html += "<h3>Regional Performance</h3><table>"
                    html += "<tr><th>Region</th><th>Total Sales</th><th>Market Share</th></tr>"
                    for region, data in result['regional_data'].items():
                        if isinstance(data, dict):
                            total = data.get('total_sales', 0)  # Get total sales for region
                            share = data.get('market_share', 0)  # Get market share percentage
                            html += f"<tr><td>{region}</td><td>${total:,.2f}</td><td>{share:.1f}%</td></tr>"
                    html += "</table>"
                
                # Handle Customer Analysis - customer segments table
                elif 'segments' in result:
                    html += "<h3>Customer Segments</h3><table>"
                    html += "<tr><th>Segment</th><th>Customers</th><th>Total Spent</th><th>Average</th></tr>"
                    for segment, data in result['segments'].items():
                        if isinstance(data, dict):
                            count = data.get('count', 0)  # Number of customers in segment
                            total = data.get('sum', 0)    # Total spending in segment
                            avg = data.get('mean', 0)     # Average spending in segment
                            html += f"<tr><td>{segment}</td><td>{count}</td><td>${total:,.2f}</td><td>${avg:,.2f}</td></tr>"
                    html += "</table>"
            
            html += "</div>"
        
        # Add footer with company information
        html += """
            <div class="footer">
                <p>Sampath Food City (PVT) Ltd | Developed by Spera Labs (PVT) Ltd</p>
                <p>APDP Module - Advanced Python Development</p>
            </div>
        </body>
        </html>
        """
        
        return html  # Return the complete HTML document