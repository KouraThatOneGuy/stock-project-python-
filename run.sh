#!/bin/bash
# Convenience script to run the Stock Investment Analyzer

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Change to the script directory
cd "$SCRIPT_DIR"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Please run setup first:"
    echo "cd $SCRIPT_DIR"
    echo "python3 setup.py"
    exit 1
fi

# Check if stock_analyzer.py exists
if [ ! -f "stock_analyzer.py" ]; then
    echo "Error: stock_analyzer.py not found in $SCRIPT_DIR"
    echo "Please make sure you're running this script from the correct directory."
    exit 1
fi

# Activate virtual environment and run the analyzer
echo "Running Stock Analyzer from: $SCRIPT_DIR"
source venv/bin/activate
python stock_analyzer.py "$@"
