#!/bin/bash
# Run the clean stock analyzer

cd "$(dirname "$0")"
source venv/bin/activate
python clean_analyzer.py "$@"
