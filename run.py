#!/usr/bin/env python3
"""
Cross-platform wrapper script to run the Stock Investment Analyzer
"""

import subprocess
import sys
import os

def main():
    """Main wrapper function"""
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    # Check if virtual environment exists
    venv_path = "venv"
    if not os.path.exists(venv_path):
        print("Virtual environment not found. Please run setup first:")
        print(f"cd {script_dir}")
        print("python3 setup.py")
        sys.exit(1)
    
    # Check if stock_analyzer.py exists
    if not os.path.exists("stock_analyzer.py"):
        print(f"Error: stock_analyzer.py not found in {script_dir}")
        print("Please make sure all files are in the correct location.")
        sys.exit(1)
    
    # Determine the correct Python executable in the virtual environment
    if os.name == 'nt':  # Windows
        venv_python = os.path.join(venv_path, "Scripts", "python.exe")
    else:  # Unix/Linux/MacOS
        venv_python = os.path.join(venv_path, "bin", "python")
    
    if not os.path.exists(venv_python):
        print(f"Error: Virtual environment Python not found at {venv_python}")
        print("Please run setup.py to create the virtual environment.")
        sys.exit(1)
    
    # Build command arguments
    cmd_args = [venv_python, "stock_analyzer.py"] + sys.argv[1:]
    
    print(f"Running Stock Analyzer from: {script_dir}")
    
    # Run the stock analyzer
    try:
        subprocess.run(cmd_args, check=False)
    except KeyboardInterrupt:
        print("\nAnalysis interrupted by user")
    except Exception as e:
        print(f"Error running stock analyzer: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
