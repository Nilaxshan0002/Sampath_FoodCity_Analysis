"""
Command Line Interface for Sampath Food City Sales Analysis System
This module provides a comprehensive CLI for interacting with the sales analysis system
"""

import sys
import os
# Add project root to Python path to enable imports from other packages
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pathlib import Path
from typing import Optional, Dict, Any
from datetime import datetime
import json
import pandas as pd
import numpy as np

from repository.sales_repository import SalesRepository  # Singleton repository for data access
from analysis.strategies import (
    BestsellerAnalysis,  # Strategy for bestseller analysis
    RegionalAnalysis,    # Strategy for regional analysis
    CustomerAnalysis,    # Strategy for customer analysis
    ProductAnalysis      # Strategy for product analysis
)
from reports.report_generator import ReportGenerator  # Facade for report generation
from utils import format_currency, format_date, get_timestamp  # Utility functions


class SalesAnalysisCLI:
    """
    Command Line Interface for the Sales Analysis System
    Handles user interaction and orchestrates application flow using a menu-driven approach
    """
    
    def __init__(self):
        """Initialize the CLI with required components and default state"""
        self.repository = SalesRepository()  # Singleton repository instance
        self.report_generator = ReportGenerator()  # Report generator facade
        self.results: Dict[str, Any] = {}  # Store analysis results
        self.running = True  # Main loop control flag
        self.data_loaded = False  # Flag indicating if data is loaded
    
    def run(self):
        """Main application loop - runs until user exits"""
        self._print_header()  # Display application header
        
        while self.running:
            try:
                self._print_menu()  # Display main menu
                choice = self._get_user_input()  # Get user input
                self._handle_choice(choice)  # Process the user's choice
            except KeyboardInterrupt:
                print("\n\n⚠️ Operation cancelled by user")
            except Exception as e:
                print(f"\n❌ Error: {e}")
                input("\nPress Enter to continue...")
    
    def _print_header(self):
        """Print application header with branding information"""
        print("\n" + "=" * 80)
        print("  🏪 SAMPATH FOOD CITY - SALES DATA ANALYSIS SYSTEM")
        print("  📊 APDP Module - Advanced Python Development")
        print("  🏢 Developed by Spera Labs (PVT) Ltd")
        print("=" * 80)
    
    def _print_menu(self):
        """Print main menu with all available options and status indicators"""
        print("\n" + "=" * 80)
        print("  MAIN MENU")
        print("=" * 80)
        
        # Menu items with their handlers
        menu_items = [
            ("1", "📂 Load Sales Data", self._load_data),
            ("2", "📊 View Data Summary", self._view_summary),
            ("3", "🔍 Run Bestseller Analysis", self._run_bestseller),
            ("4", "🌍 Run Regional Analysis", self._run_regional),
            ("5", "👤 Run Customer Analysis", self._run_customer),
            ("6", "📈 Run Product Analysis", self._run_product),
            ("7", "⚡ Run All Analyses", self._run_all_analyses),
            ("8", "📝 Generate Report", self._generate_report),
            ("9", "📋 View Results", self._view_results),
            ("10", "ℹ️ Help", self._show_help),
            ("11", "🚪 Exit", self._exit)
        ]
        
        # Display each menu item
        for key, label, _ in menu_items:
            print(f"  {key:<3} {label}")
        
        print("-" * 80)
        
        # Display status indicators
        if self.data_loaded:
            data = self.repository.get_data()
            record_count = len(data) if data is not None else 0
            print(f"✅ Data Loaded: {record_count:,} records")
        else:
            print("❌ No data loaded")
        
        if self.results:
            print(f"📊 Analyses: {len(self.results)} completed")
        else:
            print("📊 No analyses performed")
        
        print("=" * 80)
    
    def _get_user_input(self) -> str:
        """Get user input with validation"""
        return input("\n📌 Enter your choice (1-11): ").strip()
    
    def _handle_choice(self, choice: str):
        """Handle user menu choice by dispatching to the appropriate handler"""
        # Map menu choices to their handler methods
        menu_map = {
            '1': self._load_data,
            '2': self._view_summary,
            '3': self._run_bestseller,
            '4': self._run_regional,
            '5': self._run_customer,
            '6': self._run_product,
            '7': self._run_all_analyses,
            '8': self._generate_report,
            '9': self._view_results,
            '10': self._show_help,
            '11': self._exit
        }
        
        # Get the handler for the chosen option
        handler = menu_map.get(choice)
        if handler:
            handler()  # Execute the handler
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 11.")
    
    # ============================================
    # MENU ACTION METHODS
    # ============================================
    
    def _load_data(self):
        """Load sales data from CSV file with user interaction"""
        print("\n" + "=" * 60)
        print("  📂 LOAD SALES DATA")
        print("=" * 60)
        
        # Check default file path - use supermarket_sales.csv
        default_path = Path("data/supermarket_sales.csv")
        
        # If default doesn't exist, try to find any CSV file in data directory
        if not default_path.exists():
            data_dir = Path("data/")
            if data_dir.exists():
                csv_files = list(data_dir.glob("*.csv"))
                if csv_files:
                    print("\n📁 Available CSV files:")
                    for i, f in enumerate(csv_files, 1):
                        print(f"   {i}. {f.name}")
                    print("\n📌 Enter the file name (or path):")
                    file_path = self._get_file_path()
                    if not file_path:
                        print("❌ No file selected.")
                        return
                else:
                    print("❌ No CSV files found in data/ folder!")
                    print("💡 Please place your CSV file in the data/ folder.")
                    input("\nPress Enter to continue...")
                    return
            else:
                print("❌ 'data' folder not found!")
                print("💡 Please create a 'data' folder and place your CSV file inside it.")
                input("\nPress Enter to continue...")
                return
        else:
            print(f"📁 Found default data file: {default_path}")
            use_default = input("Use this file? (y/n): ").strip().lower()
            if use_default == 'y':
                file_path = str(default_path)
            else:
                file_path = self._get_file_path()
                if not file_path:
                    print("❌ No file selected.")
                    return
        
        if not file_path:
            return
        
        # Load data using repository
        print(f"\n⏳ Loading data from {file_path}...")
        
        success = self.repository.load_data(file_path)
        
        if success:
            self.data_loaded = True
            summary = self.repository.get_summary()
            
            print("\n✅ Data loaded successfully!")
            print("=" * 60)
            print(f"📊 Total Records: {summary.get('total_records', 0):,}")
            print(f"📁 Total Columns: {summary.get('total_columns', 0)}")
            print(f"🌍 Regions: {', '.join(summary.get('regions', []))}")
            print(f"💰 Total Sales: {format_currency(summary.get('total_sales', 0))}")
            print(f"🏷️ Unique Products: {summary.get('unique_products', 0)}")
            print(f"👤 Unique Customers: {summary.get('unique_customers', 0)}")
            print("=" * 60)
        else:
            print("❌ Failed to load data. Please check the file and try again.")
        
        input("\nPress Enter to continue...")
    
    def _get_file_path(self) -> Optional[str]:
        """Get file path from user with validation and retry logic"""
        print("\n📁 Enter the path to your CSV file:")
        print("   (e.g., data/supermarket_sales.csv)")
        
        file_path = input("\nPath: ").strip()
        
        if not file_path:
            return None
        
        # Check if file exists
        if not os.path.exists(file_path):
            print(f"❌ File not found: {file_path}")
            retry = input("Try again? (y/n): ").strip().lower()
            if retry == 'y':
                return self._get_file_path()  # Recursive retry
            return None
        
        return file_path
    
    def _view_summary(self):
        """View comprehensive data summary with statistics and sample data"""
        if not self.data_loaded:
            print("\n❌ No data loaded. Please load data first (Option 1).")
            input("\nPress Enter to continue...")
            return
        
        data = self.repository.get_data()
        summary = self.repository.get_summary()
        
        print("\n" + "=" * 60)
        print("  📊 DATA SUMMARY")
        print("=" * 60)
        
        # Basic information
        print(f"\n📋 General Information:")
        print(f"   Total Records: {summary.get('total_records', 0):,}")
        print(f"   Total Columns: {summary.get('total_columns', 0)}")
        
        # Sales information
        print(f"\n💰 Sales Information:")
        print(f"   Total Sales: {format_currency(summary.get('total_sales', 0))}")
        if 'TotalPrice' in data.columns:
            print(f"   Average Sale: {format_currency(data['TotalPrice'].mean())}")
            print(f"   Max Sale: {format_currency(data['TotalPrice'].max())}")
            print(f"   Min Sale: {format_currency(data['TotalPrice'].min())}")
        
        # Product information
        print(f"\n🏷️ Product Information:")
        print(f"   Unique Products: {summary.get('unique_products', 0)}")
        if 'ProductName' in data.columns:
            top_product = data.groupby('ProductName')['TotalPrice'].sum().idxmax()
            top_sales = data.groupby('ProductName')['TotalPrice'].sum().max()
            print(f"   Top Product: {top_product} ({format_currency(top_sales)})")
        
        # Customer information
        print(f"\n👤 Customer Information:")
        print(f"   Unique Customers: {summary.get('unique_customers', 0)}")
        if 'CustomerID' in data.columns:
            top_customer = data.groupby('CustomerID')['TotalPrice'].sum().idxmax()
            top_customer_sales = data.groupby('CustomerID')['TotalPrice'].sum().max()
            print(f"   Top Customer: ID {top_customer} ({format_currency(top_customer_sales)})")
        
        # Regional information
        print(f"\n🌍 Regional Information:")
        if 'Region' in data.columns:
            regions = data['Region'].value_counts()
            for region, count in regions.items():
                sales = data[data['Region'] == region]['TotalPrice'].sum()
                print(f"   {region}: {count:,} transactions, {format_currency(sales)}")
        
        # Date range information
        if 'Date' in data.columns:
            print(f"\n📅 Date Range:")
            print(f"   From: {format_date(data['Date'].min())}")
            print(f"   To: {format_date(data['Date'].max())}")
        
        print("=" * 60)
        
        # Show sample data
        print("\n📋 Sample Data (first 5 records):")
        print("-" * 60)
        print(data.head().to_string())
        
        input("\nPress Enter to continue...")
    
    def _run_bestseller(self):
        """Run bestseller analysis"""
        self._run_analysis('bestseller')
    
    def _run_regional(self):
        """Run regional analysis"""
        self._run_analysis('regional')
    
    def _run_customer(self):
        """Run customer analysis"""
        self._run_analysis('customer')
    
    def _run_product(self):
        """Run product analysis"""
        self._run_analysis('product')
    
    def _run_analysis(self, analysis_type: str):
        """Run a specific analysis type with detailed output"""
        if not self.data_loaded:
            print("\n❌ No data loaded. Please load data first (Option 1).")
            input("\nPress Enter to continue...")
            return
        
        print("\n" + "=" * 60)
        print(f"  🔍 RUNNING {analysis_type.upper()} ANALYSIS")
        print("=" * 60)
        
        try:
            # Get clean data from repository
            data = self.repository.get_clean_data()
            if data is None or data.empty:
                print("❌ No data available for analysis.")
                return
            
            # Map analysis type to strategy class
            strategies = {
                'bestseller': BestsellerAnalysis,
                'regional': RegionalAnalysis,
                'customer': CustomerAnalysis,
                'product': ProductAnalysis
            }
            
            strategy_class = strategies.get(analysis_type)
            if not strategy_class:
                print(f"❌ Unknown analysis type: {analysis_type}")
                return
            
            # Create strategy instance and run analysis
            strategy = strategy_class()
            
            print(f"\n⏳ Analyzing data for {analysis_type}...")
            result = strategy.analyze(data)
            
            # Store result for later use
            self.results[analysis_type] = result
            
            # Display summary
            print("\n✅ Analysis complete!")
            print("-" * 40)
            
            if 'summary' in result:
                print(f"📝 Summary: {result['summary']}")
            
            # Display detailed results based on type
            self._display_analysis_result(analysis_type, result)
            
        except Exception as e:
            print(f"❌ Error during analysis: {e}")
        
        input("\nPress Enter to continue...")
    
    def _display_analysis_result(self, analysis_type: str, result: Dict):
        """Display formatted analysis results based on the analysis type"""
        # Display Bestseller Analysis results
        if analysis_type == 'bestseller' and 'top_products' in result:
            print("\n🏆 Top 10 Products:")
            print("-" * 50)
            print(f"{'Rank':<6} {'Product':<25} {'Total Sales':<15}")
            print("-" * 50)
            for idx, (product, data) in enumerate(result['top_products'].items(), 1):
                if isinstance(data, dict):
                    total = data.get('sum', 0)
                    print(f"{idx:<6} {product[:24]:<25} {format_currency(total):>14}")
            
            if 'top_10_contribution' in result:
                print("-" * 50)
                print(f"📊 Top 10 Contribution: {result['top_10_contribution']:.1f}%")
        
        # Display Regional Analysis results
        elif analysis_type == 'regional' and 'regional_data' in result:
            print("\n🌍 Regional Performance:")
            print("-" * 60)
            print(f"{'Region':<15} {'Total Sales':<15} {'Avg Sale':<12} {'Market Share':<12}")
            print("-" * 60)
            for region, data in result['regional_data'].items():
                if isinstance(data, dict):
                    total = data.get('total_sales', 0)
                    avg = data.get('avg_sales', 0)
                    share = data.get('market_share', 0)
                    print(f"{region:<15} {format_currency(total):>14} {format_currency(avg):>11} {share:>11.1f}%")
            
            if 'best_region' in result:
                print("-" * 60)
                print(f"🏆 Best Region: {result['best_region']}")
        
        # Display Customer Analysis results
        elif analysis_type == 'customer' and 'segments' in result:
            print("\n👤 Customer Segments:")
            print("-" * 60)
            print(f"{'Segment':<12} {'Customers':<12} {'Total Spent':<15} {'Average':<12}")
            print("-" * 60)
            for segment, data in result['segments'].items():
                if isinstance(data, dict):
                    count = data.get('count', 0)
                    total = data.get('sum', 0)
                    avg = data.get('mean', 0)
                    print(f"{segment:<12} {count:<12,} {format_currency(total):>14} {format_currency(avg):>11}")
            
            if 'total_customers' in result:
                print("-" * 60)
                print(f"👥 Total Customers: {result['total_customers']:,}")
                print(f"📊 Total Transactions: {result.get('total_transactions', 0):,}")
                print(f"💰 Average Spent: {format_currency(result.get('avg_spent', 0))}")
        
        # Display Product Analysis results
        elif analysis_type == 'product' and 'top_performers' in result:
            print("\n📈 Top Performing Products:")
            print("-" * 60)
            print(f"{'Rank':<6} {'Product':<25} {'Total Sales':<15} {'Transactions':<12}")
            print("-" * 60)
            for idx, (product, data) in enumerate(result['top_performers'].items(), 1):
                if isinstance(data, dict):
                    total = data.get('total_sales', 0)
                    count = data.get('transaction_count', 0)
                    print(f"{idx:<6} {product[:24]:<25} {format_currency(total):>14} {count:<12}")
            
            if 'total_products' in result:
                print("-" * 60)
                print(f"📊 Total Products Analyzed: {result['total_products']}")
                print(f"💰 Total Sales: {format_currency(result.get('total_sales', 0))}")
    
    def _run_all_analyses(self):
        """Run all analysis types sequentially"""
        if not self.data_loaded:
            print("\n❌ No data loaded. Please load data first (Option 1).")
            input("\nPress Enter to continue...")
            return
        
        print("\n" + "=" * 60)
        print("  ⚡ RUNNING ALL ANALYSES")
        print("=" * 60)
        
        analyses = ['bestseller', 'regional', 'customer', 'product']
        
        for i, analysis_type in enumerate(analyses, 1):
            print(f"\n📊 {i}/{len(analyses)} Running {analysis_type} analysis...")
            self._run_analysis(analysis_type)
        
        print("\n" + "=" * 60)
        print("✅ All analyses completed successfully!")
        print(f"📊 Total Analyses: {len(self.results)}")
        print("=" * 60)
        
        input("\nPress Enter to continue...")
    
    def _clean_for_json(self, obj: Any) -> Any:
        """
        Recursively clean objects for JSON serialization
        
        Handles:
        - Tuple keys → Convert to strings
        - Pandas DataFrame/Series → Convert to dict/list
        - NumPy types → Convert to Python types
        - DateTime objects → Convert to ISO format
        - Custom objects → Convert to string
        """
        # Handle None values
        if obj is None:
            return None
        
        # Handle pandas DataFrame - convert to list of records
        if isinstance(obj, pd.DataFrame):
            return obj.to_dict('records')
        
        # Handle pandas Series - convert to dictionary
        if isinstance(obj, pd.Series):
            return obj.to_dict()
        
        # Handle pandas Timestamp - convert to ISO format
        if isinstance(obj, (pd.Timestamp, datetime)):
            return obj.isoformat()
        
        # Handle numpy integer types
        if isinstance(obj, np.integer):
            return int(obj)
        
        # Handle numpy floating types
        if isinstance(obj, np.floating):
            return float(obj)
        
        # Handle numpy arrays - convert to list
        if isinstance(obj, np.ndarray):
            return obj.tolist()
        
        # Handle numpy boolean
        if isinstance(obj, np.bool_):
            return bool(obj)
        
        # Handle dictionaries - recursively clean and fix tuple keys
        if isinstance(obj, dict):
            cleaned = {}
            for key, value in obj.items():
                # Convert tuple keys to string representation
                if isinstance(key, tuple):
                    new_key = str(key)
                # Convert numeric/boolean keys to string
                elif isinstance(key, (int, float, bool)):
                    new_key = str(key)
                else:
                    new_key = key
                
                # Recursively clean the value
                cleaned[new_key] = self._clean_for_json(value)
            return cleaned
        
        # Handle lists and tuples - recursively clean each item
        if isinstance(obj, (list, tuple)):
            return [self._clean_for_json(item) for item in obj]
        
        # Handle other non-serializable types
        if not isinstance(obj, (str, int, float, bool)):
            try:
                # Test if it's serializable
                json.dumps(obj)
                return obj
            except (TypeError, ValueError):
                # Convert to string as fallback
                return str(obj)
        
        # Return primitive types as-is
        return obj
    
    def _generate_report(self):
        """Generate report from analysis results in selected format"""
        if not self.results:
            print("\n❌ No analysis results available. Run analysis first (Options 3-7).")
            input("\nPress Enter to continue...")
            return
        
        print("\n" + "=" * 60)
        print("  📝 GENERATE REPORT")
        print("=" * 60)
        
        # Get available formats from report generator
        formats = self.report_generator.get_available_formats()
        print("\n📋 Available report formats:")
        for i, fmt in enumerate(formats, 1):
            print(f"  {i}. {fmt.upper()}")
        
        print("\n📌 Select format (enter number):")
        choice = input("Choice: ").strip()
        
        try:
            # Parse user selection
            idx = int(choice) - 1
            if idx < 0 or idx >= len(formats):
                print("❌ Invalid selection.")
                input("\nPress Enter to continue...")
                return
            
            format_type = formats[idx]
            
            # Generate and save report
            print(f"\n⏳ Generating {format_type.upper()} report...")
            
            timestamp = get_timestamp()
            filename = f"sales_report_{timestamp}.{format_type if format_type != 'text' else 'txt'}"
            
            # Clean results for JSON format to handle non-serializable types
            if format_type.lower() == 'json':
                cleaned_results = self._clean_for_json(self.results)
                filepath = self.report_generator.save(cleaned_results, format_type, filename)
            else:
                filepath = self.report_generator.save(self.results, format_type, filename)
            
            print(f"\n✅ Report generated successfully!")
            print(f"📁 Location: {filepath}")
            print(f"📊 Format: {format_type.upper()}")
            print(f"📝 Analyses: {len(self.results)}")
            
            # Show preview for text reports
            if format_type == 'text':
                print("\n📄 Preview:")
                print("-" * 60)
                report_content = self.report_generator.generate(self.results, format_type)
                preview_lines = report_content.split('\n')[:20]
                print('\n'.join(preview_lines))
                if len(report_content.split('\n')) > 20:
                    print("... (preview truncated, full report saved to file)")
                print("-" * 60)
            
        except ValueError:
            print("❌ Invalid input. Please enter a number.")
        except Exception as e:
            print(f"❌ Error generating report: {e}")
            import traceback
            traceback.print_exc()
        
        input("\nPress Enter to continue...")
    
    def _view_results(self):
        """View summary of all analysis results"""
        if not self.results:
            print("\n❌ No analysis results available. Run analysis first (Options 3-7).")
            input("\nPress Enter to continue...")
            return
        
        print("\n" + "=" * 60)
        print("  📋 ANALYSIS RESULTS")
        print("=" * 60)
        
        # Loop through each stored result and display summary
        for analysis_type, result in self.results.items():
            print(f"\n📊 {analysis_type.upper()} ANALYSIS")
            print("-" * 40)
            
            if 'error' in result:
                print(f"❌ Error: {result['error']}")
            elif 'summary' in result:
                print(f"📝 Summary: {result['summary']}")
            
            # Show key metrics based on analysis type
            if analysis_type == 'bestseller' and 'top_product' in result:
                print(f"🏆 Top Product: {result['top_product']}")
                if 'total_products' in result:
                    print(f"📊 Total Products Analyzed: {result['total_products']}")
                if 'top_10_contribution' in result:
                    print(f"📈 Top 10 Contribution: {result['top_10_contribution']:.1f}%")
            
            elif analysis_type == 'regional' and 'best_region' in result:
                print(f"🏆 Best Region: {result['best_region']}")
                print(f"🌍 Total Regions: {result.get('region_count', 0)}")
                if 'total_sales' in result:
                    print(f"💰 Total Sales: {format_currency(result['total_sales'])}")
            
            elif analysis_type == 'customer':
                print(f"👥 Total Customers: {result.get('total_customers', 0):,}")
                print(f"📊 Total Transactions: {result.get('total_transactions', 0):,}")
                if 'avg_spent' in result:
                    print(f"💰 Average Transaction: {format_currency(result['avg_spent'])}")
            
            elif analysis_type == 'product':
                print(f"📊 Total Products: {result.get('total_products', 0)}")
                if 'total_sales' in result:
                    print(f"💰 Total Sales: {format_currency(result['total_sales'])}")
        
        print("\n" + "=" * 60)
        
        input("\nPress Enter to continue...")
    
    def _show_help(self):
        """Show comprehensive help information about the system"""
        print("\n" + "=" * 80)
        print("  ℹ️ HELP - SAMPATH FOOD CITY SALES ANALYSIS SYSTEM")
        print("=" * 80)
        print("""
📖 ABOUT:
   This application analyzes sales data from Sampath Food City
   to provide business insights and actionable information.

📁 DATA REQUIREMENTS:
   Your CSV file must contain these columns:
   - Transaction ID (unique identifier)
   - CustomerID
   - ProductID
   - ProductName
   - Quantity
   - PriceperUnit
   - Date (MM/DD/YYYY format)
   - TotalPrice
   - Region (Colombo, Kalutara, Galle, or Matara)

🔍 AVAILABLE ANALYSES:
   1. Bestseller Analysis - Identifies top-selling products
   2. Regional Analysis - Analyzes performance by region
   3. Customer Analysis - Analyzes customer behavior and segments
   4. Product Analysis - Analyzes product performance trends

📝 REPORT FORMATS:
   - Text (.txt) - Human-readable format
   - JSON (.json) - Machine-readable format
   - HTML (.html) - Web-page format

💡 TIPS:
   - Always load data before running analysis
   - Run analyses before generating reports
   - Check data summary to verify data quality
   - Results are saved until you exit the application

📁 FILE LOCATIONS:
   - Data files: data/
   - Reports: reports/
   - Logs: application.log

🔧 SUPPORTED FILE TYPES:
   - CSV (.csv)

⚠️ COMMON ISSUES:
   - Ensure date format is MM/DD/YYYY
   - Check for missing required columns
   - Verify region names are correct
""")
        print("=" * 80)
        input("\nPress Enter to continue...")
    
    def _exit(self):
        """Exit the application with a farewell message"""
        print("\n" + "=" * 60)
        print("  👋 THANK YOU FOR USING")
        print("  🏪 Sampath Food City Sales Analysis System")
        print("  🏢 Developed by Spera Labs (PVT) Ltd")
        print("=" * 60)
        print("\n📊 APDP Module - Advanced Python Development")
        print("📅 " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print("\nGoodbye! 👋")
        self.running = False


def main_menu():
    """Entry point for CLI - creates and runs the CLI instance"""
    try:
        cli = SalesAnalysisCLI()  # Create CLI instance
        cli.run()  # Start the main loop
    except KeyboardInterrupt:
        print("\n\n⚠️ Application interrupted by user.")
        print("Goodbye! 👋")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("Please check your data file and try again.")


if __name__ == "__main__":
    main_menu()  # Run the CLI when script is executed directly