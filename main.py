"""
Main entry point for Sampath Food City Sales Analysis Application
APDP Module - Advanced Python Development
This module serves as the main entry point for the application
"""

import sys
import os
from pathlib import Path

# Add project root to Python path to enable imports from other packages
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.cli import SalesAnalysisCLI, main_menu


def main():
    """
    Main application entry point
    
    This function initializes and runs the Sales Analysis System.
    It handles the main application flow and error handling with appropriate exit codes.
    
    Returns:
        int: Exit code (0 for success, 1 for error)
    """
    try:
        # Display welcome banner with application information
        print("\n" + "=" * 80)
        print("  🏪 SAMPATH FOOD CITY - SALES DATA ANALYSIS SYSTEM")
        print("  📊 APDP Module - Advanced Python Development")
        print("  🏢 Developed by Spera Labs (PVT) Ltd")
        print("  📅 " + __import__('datetime').datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print("=" * 80 + "\n")
        
        # Create and run the CLI (Command Line Interface)
        cli = SalesAnalysisCLI()
        cli.run()
        
    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        print("\n\n⚠️ Application interrupted by user.") 
        print("Goodbye! 👋")
        return 1
        
    except ImportError as e:
        # Handle missing package imports
        print(f"\n❌ Import Error: {e}")
        print("Please ensure all required packages are installed:")
        print("  pip install pandas numpy python-dateutil openpyxl")
        return 1
        
    except FileNotFoundError as e:
        # Handle missing files
        print(f"\n❌ File Not Found: {e}")
        print("Please check that your data file exists and the path is correct.")
        return 1
        
    except Exception as e:
        # Handle any other unexpected errors
        print(f"\n❌ Unexpected error: {e}")
        print("Please check your data file and try again.")
        print("If the problem persists, contact support.")
        return 1
    
    return 0  # Success


def run_application():
    """
    Alternative entry point for the application
    This can be used for testing or debugging purposes.
    Sets up required directories and validates the environment.
    
    Returns:
        bool: True if setup successful, False otherwise
    """
    print("\n🚀 Starting Sampath Food City Sales Analysis System...")
    print("📊 Version: 1.0.0")
    print("🔧 Loading modules...")
    
    try:
        # Check and create required directories if they don't exist
        directories = ['data', 'reports', 'logs']
        for directory in directories:
            Path(directory).mkdir(exist_ok=True)  # Create directory with parents if needed
            print(f"   ✅ {directory}/ directory ready")
        
        print("   ✅ Application ready!\n")
        
    except Exception as e:
        print(f"   ❌ Error setting up directories: {e}")
        return False
    
    return True


if __name__ == "__main__":
    # Run application setup to ensure directories exist
    if not run_application():
        sys.exit(1)  # Exit with error code if setup fails
    
    # Run main application
    sys.exit(main())  # Exit with the return code from main()