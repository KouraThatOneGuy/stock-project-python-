#!/usr/bin/env python3
"""
Stock Investment Analyzer
Analyzes stocks using 3-day moving averages to determine investment potential
"""

import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import sys
from colorama import init, Fore, Style
from tabulate import tabulate

# Initialize colorama for cross-platform colored output
init()

class StockAnalyzer:
    def __init__(self):
        """Initialize the Stock Analyzer"""
        self.analysis_period = 30  # days of historical data to analyze
        
    def fetch_stock_data(self, symbol: str, period: str = "1mo") -> Optional[pd.DataFrame]:
        """
        Fetch stock data for a given symbol
        
        Args:
            symbol: Stock ticker symbol (e.g., 'AAPL', 'GOOGL')
            period: Period for historical data ('1mo', '3mo', '6mo', '1y')
            
        Returns:
            DataFrame with stock data or None if error
        """
        try:
            stock = yf.Ticker(symbol)
            data = stock.history(period=period)
            
            if data.empty:
                print(f"{Fore.RED}Error: No data found for symbol {symbol}{Style.RESET_ALL}")
                return None
                
            return data
            
        except Exception as e:
            print(f"{Fore.RED}Error fetching data for {symbol}: {str(e)}{Style.RESET_ALL}")
            return None
    
    def calculate_moving_averages(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate various moving averages including 3-day average
        
        Args:
            data: Stock price DataFrame
            
        Returns:
            DataFrame with additional moving average columns
        """
        # Calculate moving averages
        data['3_day_avg'] = data['Close'].rolling(window=3).mean()
        data['5_day_avg'] = data['Close'].rolling(window=5).mean()
        data['10_day_avg'] = data['Close'].rolling(window=10).mean()
        data['20_day_avg'] = data['Close'].rolling(window=20).mean()
        
        # Calculate volume moving average
        data['volume_3_day_avg'] = data['Volume'].rolling(window=3).mean()
        
        return data
    
    def calculate_technical_indicators(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate additional technical indicators
        
        Args:
            data: Stock price DataFrame with moving averages
            
        Returns:
            DataFrame with technical indicators
        """
        # Price momentum (3-day change percentage)
        data['3_day_momentum'] = ((data['Close'] - data['Close'].shift(3)) / data['Close'].shift(3)) * 100
        
        # Relative strength (current price vs 3-day average)
        data['relative_strength'] = ((data['Close'] - data['3_day_avg']) / data['3_day_avg']) * 100
        
        # Volume trend (current volume vs 3-day average)
        data['volume_trend'] = ((data['Volume'] - data['volume_3_day_avg']) / data['volume_3_day_avg']) * 100
        
        # Volatility (3-day standard deviation of returns)
        data['daily_return'] = data['Close'].pct_change()
        data['volatility_3_day'] = data['daily_return'].rolling(window=3).std() * np.sqrt(3) * 100
        
        return data
    
    def analyze_investment_potential(self, data: pd.DataFrame, symbol: str) -> Dict:
        """
        Analyze investment potential based on various factors
        
        Args:
            data: Stock data with technical indicators
            symbol: Stock ticker symbol
            
        Returns:
            Dictionary with analysis results
        """
        if len(data) < 3:
            return {
                'symbol': symbol,
                'recommendation': 'INSUFFICIENT_DATA',
                'score': 0,
                'reasons': ['Not enough data for analysis (need at least 3 days)']
            }
        
        # Get latest values
        latest = data.iloc[-1]
        current_price = latest['Close']
        three_day_avg = latest['3_day_avg']
        momentum = latest['3_day_momentum']
        relative_strength = latest['relative_strength']
        volume_trend = latest['volume_trend']
        volatility = latest['volatility_3_day']
        
        # Initialize scoring
        score = 50  # Start with neutral score
        reasons = []
        
        # Factor 1: Price vs 3-day average (weight: 25%)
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
                reasons.append(f"Concerning downward trend: {relative_strength:.1f}% below 3-day avg")
            else:
                score -= 5
                reasons.append(f"Slight downward pressure: {relative_strength:.1f}% below 3-day avg")
        
        # Factor 2: 3-day momentum (weight: 20%)
        if momentum > 5:
            score += 12
            reasons.append(f"Strong positive momentum: {momentum:.1f}% over 3 days")
        elif momentum > 1:
            score += 6
            reasons.append(f"Positive momentum: {momentum:.1f}% over 3 days")
        elif momentum < -5:
            score -= 12
            reasons.append(f"Negative momentum: {momentum:.1f}% over 3 days")
        elif momentum < -1:
            score -= 6
            reasons.append(f"Slight negative momentum: {momentum:.1f}% over 3 days")
        
        # Factor 3: Volume trend (weight: 15%)
        if not pd.isna(volume_trend):
            if volume_trend > 20:
                score += 8
                reasons.append(f"High volume activity: {volume_trend:.1f}% above average")
            elif volume_trend > 0:
                score += 4
                reasons.append(f"Increased volume: {volume_trend:.1f}% above average")
            elif volume_trend < -20:
                score -= 4
                reasons.append(f"Low volume concern: {volume_trend:.1f}% below average")
        
        # Factor 4: Volatility assessment (weight: 15%)
        if not pd.isna(volatility):
            if volatility > 8:
                score -= 10
                reasons.append(f"High volatility risk: {volatility:.1f}%")
            elif volatility > 4:
                score -= 5
                reasons.append(f"Moderate volatility: {volatility:.1f}%")
            elif volatility < 2:
                score += 5
                reasons.append(f"Low volatility (stable): {volatility:.1f}%")
        
        # Factor 5: Multi-timeframe trend alignment (weight: 25%)
        if len(data) >= 20:
            price_vs_5day = ((current_price - latest['5_day_avg']) / latest['5_day_avg']) * 100
            price_vs_10day = ((current_price - latest['10_day_avg']) / latest['10_day_avg']) * 100
            price_vs_20day = ((current_price - latest['20_day_avg']) / latest['20_day_avg']) * 100
            
            trend_alignment = 0
            if price_vs_5day > 0:
                trend_alignment += 1
            if price_vs_10day > 0:
                trend_alignment += 1
            if price_vs_20day > 0:
                trend_alignment += 1
            
            if trend_alignment == 3:
                score += 15
                reasons.append("Strong trend alignment across all timeframes")
            elif trend_alignment == 2:
                score += 8
                reasons.append("Good trend alignment")
            elif trend_alignment == 0:
                score -= 10
                reasons.append("Weak trend - below all moving averages")
        
        # Cap the score between 0 and 100
        score = max(0, min(100, score))
        
        # Determine recommendation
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
            'symbol': symbol,
            'current_price': current_price,
            '3_day_avg': three_day_avg,
            'recommendation': recommendation,
            'score': score,
            'momentum': momentum,
            'relative_strength': relative_strength,
            'volume_trend': volume_trend,
            'volatility': volatility,
            'reasons': reasons
        }
    
    def analyze_stock(self, symbol: str) -> Dict:
        """
        Complete analysis pipeline for a single stock
        
        Args:
            symbol: Stock ticker symbol
            
        Returns:
            Analysis results dictionary
        """
        print(f"{Fore.CYAN}Analyzing {symbol}...{Style.RESET_ALL}")
        
        # Fetch data
        data = self.fetch_stock_data(symbol.upper())
        if data is None:
            return {
                'symbol': symbol,
                'recommendation': 'ERROR',
                'score': 0,
                'reasons': ['Failed to fetch stock data']
            }
        
        # Calculate indicators
        data = self.calculate_moving_averages(data)
        data = self.calculate_technical_indicators(data)
        
        # Analyze investment potential
        analysis = self.analyze_investment_potential(data, symbol.upper())
        
        return analysis
    
    def format_recommendation_color(self, recommendation: str) -> str:
        """Format recommendation with appropriate color"""
        colors = {
            'STRONG_BUY': Fore.GREEN + Style.BRIGHT,
            'BUY': Fore.GREEN,
            'HOLD': Fore.YELLOW,
            'WEAK_SELL': Fore.MAGENTA,
            'SELL': Fore.RED,
            'ERROR': Fore.RED,
            'INSUFFICIENT_DATA': Fore.YELLOW
        }
        
        color = colors.get(recommendation, '')
        return f"{color}{recommendation}{Style.RESET_ALL}"
    
    def print_analysis_results(self, results: List[Dict]):
        """
        Print formatted analysis results
        
        Args:
            results: List of analysis result dictionaries
        """
        if not results:
            print(f"{Fore.RED}No results to display{Style.RESET_ALL}")
            return
        
        # Prepare table data
        table_data = []
        for result in results:
            symbol = result['symbol']
            recommendation = self.format_recommendation_color(result['recommendation'])
            score = result['score']
            
            # Format price data if available
            current_price = result.get('current_price', 'N/A')
            three_day_avg = result.get('3_day_avg', 'N/A')
            momentum = result.get('momentum', 'N/A')
            
            if isinstance(current_price, (int, float)):
                current_price = f"${current_price:.2f}"
            if isinstance(three_day_avg, (int, float)):
                three_day_avg = f"${three_day_avg:.2f}"
            if isinstance(momentum, (int, float)):
                momentum = f"{momentum:.1f}%"
            
            table_data.append([
                symbol,
                recommendation,
                f"{score}/100",
                current_price,
                three_day_avg,
                momentum
            ])
        
        headers = ["Symbol", "Recommendation", "Score", "Current Price", "3-Day Avg", "3-Day Momentum"]
        print(f"\n{Fore.CYAN}{Style.BRIGHT}STOCK ANALYSIS RESULTS{Style.RESET_ALL}")
        print(tabulate(table_data, headers=headers, tablefmt="grid"))
        
        # Print detailed reasons for each stock
        for result in results:
            if result['reasons']:
                print(f"\n{Fore.CYAN}{Style.BRIGHT}{result['symbol']} - Analysis Details:{Style.RESET_ALL}")
                for i, reason in enumerate(result['reasons'], 1):
                    print(f"  {i}. {reason}")


def main():
    """Main program entry point"""
    analyzer = StockAnalyzer()
    
    print(f"{Fore.CYAN}{Style.BRIGHT}=== Stock Investment Analyzer ==={Style.RESET_ALL}")
    print("This tool analyzes stocks using 3-day moving averages and other technical indicators")
    print("to help determine investment potential.\n")
    
    if len(sys.argv) > 1:
        # Use command line arguments
        symbols = [arg.upper() for arg in sys.argv[1:]]
    else:
        # Interactive mode
        print("Enter stock symbols separated by spaces (e.g., AAPL GOOGL MSFT):")
        user_input = input("> ").strip()
        
        if not user_input:
            print("No symbols provided. Using example symbols: AAPL GOOGL MSFT")
            symbols = ['AAPL', 'GOOGL', 'MSFT']
        else:
            symbols = [s.upper() for s in user_input.split()]
    
    print(f"\nAnalyzing symbols: {', '.join(symbols)}\n")
    
    # Analyze each stock
    results = []
    for symbol in symbols:
        try:
            result = analyzer.analyze_stock(symbol)
            results.append(result)
        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}Analysis interrupted by user{Style.RESET_ALL}")
            break
        except Exception as e:
            print(f"{Fore.RED}Error analyzing {symbol}: {str(e)}{Style.RESET_ALL}")
            results.append({
                'symbol': symbol,
                'recommendation': 'ERROR',
                'score': 0,
                'reasons': [f'Analysis error: {str(e)}']
            })
    
    # Display results
    if results:
        analyzer.print_analysis_results(results)
        
        print(f"\n{Fore.YELLOW}{Style.BRIGHT}DISCLAIMER:{Style.RESET_ALL}")
        print("This analysis is for educational purposes only and should not be considered")
        print("as financial advice. Always conduct your own research and consult with")
        print("financial professionals before making investment decisions.")
    
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Program interrupted by user{Style.RESET_ALL}")
        sys.exit(1)
