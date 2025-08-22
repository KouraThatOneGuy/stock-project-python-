#!/usr/bin/env python3
"""
Debug version of Stock Investment Analyzer
"""

import sys
import warnings
warnings.filterwarnings('ignore')

print("🔍 Starting debug analyzer...")
print(f"Python version: {sys.version}")

try:
    print("📦 Importing libraries...")
    import yfinance as yf
    print("✅ yfinance imported successfully")
    
    import pandas as pd
    print("✅ pandas imported successfully")
    
    import numpy as np
    print("✅ numpy imported successfully")
    
    from colorama import init, Fore, Style
    init()
    print("✅ colorama imported successfully")
    
    from tabulate import tabulate
    print("✅ tabulate imported successfully")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)

def test_stock_fetch(symbol):
    """Test fetching stock data"""
    print(f"\n🔍 Testing data fetch for {symbol}...")
    try:
        ticker = yf.Ticker(symbol)
        print(f"✅ Ticker created for {symbol}")
        
        data = ticker.history(period="1mo")
        print(f"✅ Data fetched: {len(data)} rows")
        
        if data.empty:
            print(f"❌ No data returned for {symbol}")
            return False
            
        print(f"📊 Latest price: ${data['Close'].iloc[-1]:.2f}")
        return True
        
    except Exception as e:
        print(f"❌ Error fetching {symbol}: {e}")
        return False

def main():
    """Main debug function"""
    print(f"\n{Fore.CYAN}=== Stock Analyzer Debug Mode ==={Style.RESET_ALL}")
    
    # Get symbols to test
    if len(sys.argv) > 1:
        symbols = [s.upper() for s in sys.argv[1:]]
    else:
        symbols = ['AAPL']  # Default test symbol
    
    print(f"🎯 Testing symbols: {', '.join(symbols)}")
    
    # Test each symbol
    for symbol in symbols:
        success = test_stock_fetch(symbol)
        if success:
            print(f"✅ {symbol} test passed")
        else:
            print(f"❌ {symbol} test failed")
    
    print(f"\n{Fore.GREEN}Debug complete! If all tests passed, the main program should work.{Style.RESET_ALL}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Debug interrupted by user{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}Unexpected error: {e}{Style.RESET_ALL}")
        import traceback
        traceback.print_exc()
