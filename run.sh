#!/bin/bash
# Convenience script to run the Stock Investment Analyzer

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Please run setup.py first:"
    echo "python3 setup.py"
    exit 1
fi

# Activate virtual environment and run the analyzer
source venv/bin/activate
python stock_analyzer.py "$@"
