#!/usr/bin/env python3
"""
Clean Stock Investment Analyzer - Minimal verbose output
"""

import sys
import warnings
import os

# Suppress all warnings and verbose output
warnings.filterwarnings('ignore')
os.environ['PYTHONWARNINGS'] = 'ignore'

try:
    import yfinance as yf
    import pandas as pd
    import numpy as np
    from colorama import init, Fore, Style
    from tabulate import tabulate
    init()
except ImportError as e:
    print(f"❌ Missing required library: {e}")
    print("Please run: pip install -r requirements.txt")
    sys.exit(1)

class QuietStockAnalyzer:
    def __init__(self):
        self.analysis_period = 30
        
    def fetch_stock_data(self, symbol, period="1mo"):
        """Fetch stock data quietly"""
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                stock = yf.Ticker(symbol)
                data = stock.history(period=period)
                return data if not data.empty else None
        except:
            return None
    
    def calculate_indicators(self, data):
        """Calculate technical indicators"""
        # Moving averages
        data['3_day_avg'] = data['Close'].rolling(window=3).mean()
        data['5_day_avg'] = data['Close'].rolling(window=5).mean()
        data['10_day_avg'] = data['Close'].rolling(window=10).mean()
        data['20_day_avg'] = data['Close'].rolling(window=20).mean()
        data['volume_3_day_avg'] = data['Volume'].rolling(window=3).mean()
        
        # Technical indicators
        data['3_day_momentum'] = ((data['Close'] - data['Close'].shift(3)) / data['Close'].shift(3)) * 100
        data['relative_strength'] = ((data['Close'] - data['3_day_avg']) / data['3_day_avg']) * 100
        data['volume_trend'] = ((data['Volume'] - data['volume_3_day_avg']) / data['volume_3_day_avg']) * 100
        data['daily_return'] = data['Close'].pct_change()
        data['volatility_3_day'] = data['daily_return'].rolling(window=3).std() * np.sqrt(3) * 100
        
        return data
    
    def analyze_stock(self, symbol):
        """Analyze a single stock"""
        data = self.fetch_stock_data(symbol.upper())
        if data is None or len(data) < 3:
            return {
                'symbol': symbol,
                'recommendation': 'ERROR',
                'score': 0,
                'error': 'No data available'
            }
        
        data = self.calculate_indicators(data)
        latest = data.iloc[-1]
        
        # Scoring logic (simplified)
        score = 50
        reasons = []
        
        current_price = latest['Close']
        three_day_avg = latest['3_day_avg']
        momentum = latest['3_day_momentum']
        relative_strength = latest['relative_strength']
        
        # Price vs 3-day average
        if current_price > three_day_avg:
            if relative_strength > 2:
                score += 15
                reasons.append(f"Strong upward trend: {relative_strength:.1f}% above 3-day avg")
            elif relative_strength > 0:
                score += 8
                reasons.append(f"Mild upward trend: {relative_strength:.1f}% above 3-day avg")
        else:
            if relative_strength < -2:
                score -= 15
                reasons.append(f"Downward trend: {relative_strength:.1f}% below 3-day avg")
            else:
                score -= 5
                reasons.append(f"Below 3-day avg: {relative_strength:.1f}%")
        
        # Momentum
        if momentum > 5:
            score += 12
            reasons.append(f"Strong momentum: {momentum:.1f}%")
        elif momentum > 1:
            score += 6
            reasons.append(f"Positive momentum: {momentum:.1f}%")
        elif momentum < -5:
            score -= 12
            reasons.append(f"Negative momentum: {momentum:.1f}%")
        
        score = max(0, min(100, score))
        
        # Recommendation
        if score >= 75:
            recommendation = "STRONG_BUY"
        elif score >= 60:
            recommendation = "BUY"
        elif score >= 40:
            recommendation = "HOLD"
        elif score >= 25:
            recommendation = "WEAK_SELL"
        else:
            recommendation = "SELL"
        
        return {
            'symbol': symbol.upper(),
            'current_price': current_price,
            '3_day_avg': three_day_avg,
            'recommendation': recommendation,
            'score': score,
            'momentum': momentum,
            'reasons': reasons
        }
    
    def format_results(self, results):
        """Format and display results"""
        if not results:
            print("No results to display")
            return
        
        # Table data
        table_data = []
        for result in results:
            if 'error' in result:
                table_data.append([
                    result['symbol'],
                    f"{Fore.RED}ERROR{Style.RESET_ALL}",
                    "N/A",
                    "N/A",
                    "N/A",
                    "N/A"
                ])
                continue
                
            colors = {
                'STRONG_BUY': Fore.GREEN + Style.BRIGHT,
                'BUY': Fore.GREEN,
                'HOLD': Fore.YELLOW,
                'WEAK_SELL': Fore.MAGENTA,
                'SELL': Fore.RED
            }
            
            color = colors.get(result['recommendation'], '')
            recommendation = f"{color}{result['recommendation']}{Style.RESET_ALL}"
            
            table_data.append([
                result['symbol'],
                recommendation,
                f"{result['score']}/100",
                f"${result['current_price']:.2f}",
                f"${result['3_day_avg']:.2f}",
                f"{result['momentum']:.1f}%"
            ])
        
        headers = ["Symbol", "Recommendation", "Score", "Current Price", "3-Day Avg", "3-Day Momentum"]
        print(f"\n{Fore.CYAN}{Style.BRIGHT}RESULTS{Style.RESET_ALL}")
        print(tabulate(table_data, headers=headers, tablefmt="grid"))
        
        # Details
        for result in results:
            if 'error' not in result and result['reasons']:
                print(f"\n{Fore.CYAN}{result['symbol']}:{Style.RESET_ALL}")
                for reason in result['reasons']:
                    print(f"  • {reason}")

def main():
    """Main function"""
    print(f"{Fore.CYAN}Stock Investment Analyzer{Style.RESET_ALL}")
    
    if len(sys.argv) > 1:
        symbols = [s.upper() for s in sys.argv[1:]]
    else:
        try:
            user_input = input("Enter symbols (e.g., AAPL GOOGL): ").strip()
            if not user_input:
                symbols = ['AAPL']
            else:
                symbols = user_input.split()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            return
    
    analyzer = QuietStockAnalyzer()
    results = []
    
    for symbol in symbols:
        print(f"Analyzing {symbol}...", end=" ")
        result = analyzer.analyze_stock(symbol)
        results.append(result)
        if 'error' in result:
            print("❌")
        else:
            print("✅")
    
    analyzer.format_results(results)
    
    print(f"\n{Fore.YELLOW}Disclaimer: Educational purposes only. Not financial advice.{Style.RESET_ALL}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)
