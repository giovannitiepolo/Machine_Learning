#!/usr/bin/env python3
"""
Generate Gold Returns Chart for 2025

This script fetches gold price data for 2025 and creates comprehensive
visualizations showing price movements, daily returns, and cumulative returns.
"""

import sys
import os

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.data.fetchers import GoldDataFetcher
from src.charts.gold_returns import GoldReturnsChart


def main():
    """Main function to generate the gold returns chart"""

    print("=" * 60)
    print("GOLD RETURNS CHART GENERATOR - 2025")
    print("=" * 60)

    # Initialize the data fetcher
    print("\n[1/4] Initializing data fetcher...")
    fetcher = GoldDataFetcher(ticker='GLD')  # SPDR Gold Trust ETF

    # Fetch 2025 data
    print("[2/4] Fetching gold price data for 2025...")
    try:
        data = fetcher.fetch_year_data(2025)
        print(f"      Successfully fetched {len(data)} days of data")
    except Exception as e:
        print(f"      Error: {e}")
        sys.exit(1)

    # Calculate statistics
    print("[3/4] Calculating returns and statistics...")
    stats = fetcher.get_summary_stats(data)

    # Create and save charts
    print("[4/4] Generating charts...")
    chart_creator = GoldReturnsChart(data)

    # Create comprehensive chart
    output_file_comprehensive = '/home/user/Machine_Learning/gold_returns_2025_comprehensive.png'
    chart_creator.create_comprehensive_chart(
        title="Gold Returns Analysis 2025",
        save_path=output_file_comprehensive
    )

    # Create summary chart
    output_file_summary = '/home/user/Machine_Learning/gold_returns_2025_summary.png'
    chart_creator.create_summary_chart(
        title="Gold Returns Summary 2025",
        save_path=output_file_summary
    )

    # Print statistics
    chart_creator.print_statistics(stats)

    print("\nCharts generated successfully!")
    print(f"  - Comprehensive chart: {output_file_comprehensive}")
    print(f"  - Summary chart: {output_file_summary}")
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
