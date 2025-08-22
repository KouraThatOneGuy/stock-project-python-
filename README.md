# Stock Investment Analyzer

A Python program that analyzes stocks using 3-day moving averages and other technical indicators to help determine investment potential.

## Features

- **3-Day Moving Average Analysis**: Core analysis based on 3-day price averages
- **Multiple Technical Indicators**: 
  - Price momentum (3-day change percentage)
  - Relative strength vs 3-day average
  - Volume trend analysis
  - Volatility assessment
  - Multi-timeframe trend alignment (5, 10, 20-day averages)
- **Investment Scoring**: 0-100 point scoring system with clear recommendations
- **Real-time Data**: Fetches live stock data from Yahoo Finance
- **Colorized Output**: Easy-to-read colored terminal output
- **Batch Analysis**: Analyze multiple stocks at once

## Installation

1. **Clone or download** this project to your local machine
2. **Install dependencies** using pip:

```bash
pip install -r requirements.txt
```

### Dependencies
- `yfinance` - For fetching stock data from Yahoo Finance
- `pandas` - For data manipulation and analysis
- `numpy` - For numerical computations
- `colorama` - For colored terminal output
- `tabulate` - For formatted table display

## Usage

### Method 1: Direct Usage (Recommended)

First, activate the virtual environment, then run the analyzer:

```bash
# Navigate to the project directory
cd /Users/admin/Documents/stock-project

# Activate virtual environment
source venv/bin/activate

# Run the analyzer
python stock_analyzer.py AAPL GOOGL MSFT TSLA
```

### Method 2: Using Convenience Scripts

**Option A: Python wrapper (cross-platform):**
```bash
# Can be run from anywhere
python3 /Users/admin/Documents/stock-project/run.py AAPL GOOGL MSFT
```

**Option B: Bash script (Unix/Mac/Linux only):**
```bash
# Must be run from the project directory
cd /Users/admin/Documents/stock-project
./run.sh AAPL GOOGL MSFT
```

### Interactive Mode

Run without arguments for interactive mode:

```bash
# After activating virtual environment
python stock_analyzer.py

# Or using wrapper scripts
python3 run.py
./run.sh
```

Then enter stock symbols when prompted:
```
Enter stock symbols separated by spaces (e.g., AAPL GOOGL MSFT):
> AAPL TSLA NVDA
```

### Example Output

```
=== Stock Investment Analyzer ===
This tool analyzes stocks using 3-day moving averages and other technical indicators
to help determine investment potential.

Analyzing symbols: AAPL, GOOGL, MSFT

Analyzing AAPL...
Analyzing GOOGL...
Analyzing MSFT...

STOCK ANALYSIS RESULTS
┌────────┬─────────────────┬─────────┬───────────────┬─────────────┬─────────────────┐
│ Symbol │ Recommendation  │ Score   │ Current Price │ 3-Day Avg   │ 3-Day Momentum  │
├────────┼─────────────────┼─────────┼───────────────┼─────────────┼─────────────────┤
│ AAPL   │ BUY            │ 68/100  │ $174.50       │ $173.20     │ 2.3%            │
│ GOOGL  │ HOLD           │ 45/100  │ $139.80       │ $140.90     │ -1.2%           │
│ MSFT   │ STRONG_BUY     │ 82/100  │ $378.85       │ $375.60     │ 3.8%            │
└────────┴─────────────────┴─────────┴───────────────┴─────────────┴─────────────────┘

AAPL - Analysis Details:
  1. Mild upward trend: 0.8% above 3-day avg
  2. Positive momentum: 2.3% over 3 days
  3. Increased volume: 15.2% above average
  4. Low volatility (stable): 1.8%
  5. Good trend alignment

GOOGL - Analysis Details:
  1. Slight downward pressure: -0.8% below 3-day avg
  2. Slight negative momentum: -1.2% over 3 days
  3. Low volume concern: -25.3% below average
  4. Moderate volatility: 4.2%

MSFT - Analysis Details:
  1. Strong upward trend: 2.1% above 3-day avg
  2. Strong positive momentum: 3.8% over 3 days
  3. High volume activity: 28.7% above average
  4. Low volatility (stable): 1.5%
  5. Strong trend alignment across all timeframes
```

## How It Works

### Analysis Methodology

The program evaluates stocks using a weighted scoring system (0-100 points):

1. **Price vs 3-Day Average (25% weight)**
   - Compares current price to 3-day moving average
   - Awards points for upward trends, deducts for downward trends

2. **3-Day Momentum (20% weight)**
   - Calculates percentage change over the last 3 days
   - Strong positive momentum gets higher scores

3. **Volume Trend (15% weight)**
   - Compares current volume to 3-day volume average
   - Higher than average volume often indicates interest

4. **Volatility Assessment (15% weight)**
   - Measures 3-day price volatility
   - Lower volatility is generally preferred for stability

5. **Multi-timeframe Trend Alignment (25% weight)**
   - Checks alignment across 5, 10, and 20-day moving averages
   - Consistent trends across timeframes indicate strength

### Investment Recommendations

Based on the final score:

- **STRONG_BUY** (75-100): Excellent investment potential
- **BUY** (60-74): Good investment opportunity  
- **HOLD** (40-59): Neutral - monitor for changes
- **WEAK_SELL** (25-39): Consider selling or avoiding
- **SELL** (0-24): Strong sell recommendation

## Supported Stock Symbols

The program works with any stock symbol available on Yahoo Finance, including:

- **US Stocks**: AAPL, GOOGL, MSFT, TSLA, NVDA, AMZN, META, etc.
- **ETFs**: SPY, QQQ, VOO, VTI, etc.
- **International**: Use appropriate suffixes (e.g., ASML.AS for European stocks)
- **Cryptocurrencies**: BTC-USD, ETH-USD, etc.

## Limitations and Disclaimers

### Important Disclaimers

⚠️ **This analysis is for educational purposes only and should not be considered as financial advice.** 

⚠️ **Always conduct your own research and consult with financial professionals before making investment decisions.**

### Technical Limitations

- **Short-term Focus**: Analysis is based on recent 3-day trends and may not reflect long-term fundamentals
- **Technical Analysis Only**: Does not consider company fundamentals, news, or market conditions
- **Market Hours**: Data freshness depends on market hours and Yahoo Finance updates
- **Internet Required**: Requires active internet connection to fetch stock data

## Troubleshooting

### Common Issues

1. **"No data found for symbol"**
   - Check if the stock symbol is correct
   - Verify the stock is actively traded
   - Some international stocks may need specific suffixes

2. **Network/API Errors**
   - Check your internet connection
   - Yahoo Finance API may be temporarily unavailable
   - Try again after a few minutes

3. **Installation Issues**
   - Make sure you have Python 3.7 or higher
   - Install dependencies with: `pip install -r requirements.txt`
   - On some systems, use `python3` instead of `python`

### Getting Help

If you encounter issues:
1. Check that all dependencies are installed correctly
2. Verify stock symbols are valid and actively traded
3. Ensure you have a stable internet connection

## Example Use Cases

### Portfolio Review
```bash
# Analyze your current holdings
python stock_analyzer.py AAPL MSFT GOOGL AMZN TSLA
```

### Sector Analysis
```bash
# Compare tech stocks
python stock_analyzer.py AAPL MSFT GOOGL NVDA AMD INTC
```

### ETF Comparison
```bash
# Compare broad market ETFs
python stock_analyzer.py SPY QQQ VTI VOO
```

### Cryptocurrency Analysis
```bash
# Analyze crypto positions
python stock_analyzer.py BTC-USD ETH-USD ADA-USD
```

## Future Enhancements

Potential improvements for future versions:
- Support for different time periods (5-day, 7-day averages)
- Integration with fundamental analysis data
- Portfolio optimization suggestions
- Historical backtesting capabilities
- Export results to CSV/JSON
- Web interface
- Real-time alerts and monitoring

## License

This project is provided as-is for educational purposes. Feel free to modify and distribute according to your needs.
