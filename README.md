# Gold Returns Chart 2025

A Python application to visualize gold price returns for 2025, including price movements, daily returns, and cumulative returns.

## Features

- Fetches real-time gold price data using the GLD (SPDR Gold Trust) ETF
- Calculates daily and cumulative returns
- Generates comprehensive visualizations
- Provides statistical summary of performance

## Installation

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Quick Start

Run the main script to generate gold returns charts for 2025:

```bash
python generate_gold_chart.py
```

This will:
1. Fetch gold price data for 2025
2. Calculate returns and statistics
3. Generate two chart files:
   - `gold_returns_2025_comprehensive.png` - Detailed 3-panel chart
   - `gold_returns_2025_summary.png` - Summary 2-panel chart

### Output

The script generates:

1. **Comprehensive Chart** (3 panels):
   - Gold price over time
   - Daily returns (bar chart)
   - Cumulative returns

2. **Summary Chart** (2 panels):
   - Gold price overview
   - Cumulative returns

3. **Statistics**:
   - Starting and ending prices
   - Total return percentage
   - Mean daily return
   - Volatility (standard deviation)
   - Best and worst trading days

## Project Structure

```
Machine_Learning/
├── README.md
├── requirements.txt
├── generate_gold_chart.py          # Main script
├── src/
│   ├── __init__.py
│   ├── data/
│   │   ├── __init__.py
│   │   └── fetchers.py            # Data fetching module
│   └── charts/
│       ├── __init__.py
│       └── gold_returns.py        # Chart visualization module
```

## Dependencies

- pandas >= 1.3.0
- numpy >= 1.21.0
- matplotlib >= 3.4.0
- yfinance >= 0.1.70

## Data Source

This application uses Yahoo Finance data via the `yfinance` library, tracking the GLD ETF (SPDR Gold Trust), which is a widely-used proxy for gold prices.

## Examples

### Custom Usage

You can also use the modules programmatically:

```python
from src.data.fetchers import GoldDataFetcher
from src.charts.gold_returns import GoldReturnsChart

# Fetch data
fetcher = GoldDataFetcher()
data = fetcher.fetch_year_data(2025)
stats = fetcher.get_summary_stats(data)

# Create charts
chart = GoldReturnsChart(data)
fig = chart.create_comprehensive_chart(save_path='my_chart.png')
chart.print_statistics(stats)
```

## License

MIT License
