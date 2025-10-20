"""Gold Returns Chart Visualization"""

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd
from typing import Optional, Tuple


class GoldReturnsChart:
    """Create visualizations for Gold Returns data"""

    def __init__(self, data: pd.DataFrame):
        """
        Initialize the chart creator

        Args:
            data: DataFrame with gold price and returns data
        """
        self.data = data

    def create_comprehensive_chart(
        self,
        title: str = "Gold Returns Analysis",
        figsize: Tuple[int, int] = (14, 10),
        save_path: Optional[str] = None
    ) -> plt.Figure:
        """
        Create a comprehensive chart with price, daily returns, and cumulative returns

        Args:
            title: Main title for the chart
            figsize: Figure size as (width, height)
            save_path: Optional path to save the figure

        Returns:
            matplotlib Figure object
        """
        fig, axes = plt.subplots(3, 1, figsize=figsize)
        fig.suptitle(title, fontsize=16, fontweight='bold')

        # Subplot 1: Gold Price
        axes[0].plot(self.data.index, self.data['Close'], linewidth=2, color='gold')
        axes[0].set_title('Gold Price (USD)', fontsize=12, fontweight='bold')
        axes[0].set_ylabel('Price ($)', fontsize=10)
        axes[0].grid(True, alpha=0.3, linestyle='--')
        axes[0].xaxis.set_major_formatter(mdates.DateFormatter('%b %d'))
        axes[0].tick_params(axis='x', rotation=45)

        # Subplot 2: Daily Returns
        colors = ['green' if x >= 0 else 'red' for x in self.data['Daily_Returns']]
        axes[1].bar(self.data.index, self.data['Daily_Returns'], color=colors, alpha=0.6, width=0.8)
        axes[1].axhline(y=0, color='black', linestyle='-', linewidth=0.5)
        axes[1].set_title('Daily Returns (%)', fontsize=12, fontweight='bold')
        axes[1].set_ylabel('Daily Return (%)', fontsize=10)
        axes[1].grid(True, alpha=0.3, linestyle='--', axis='y')
        axes[1].xaxis.set_major_formatter(mdates.DateFormatter('%b %d'))
        axes[1].tick_params(axis='x', rotation=45)

        # Subplot 3: Cumulative Returns
        color = 'green' if self.data['Cumulative_Returns'].iloc[-1] >= 0 else 'red'
        axes[2].plot(self.data.index, self.data['Cumulative_Returns'], linewidth=2, color=color)
        axes[2].fill_between(self.data.index, self.data['Cumulative_Returns'], 0, alpha=0.3, color=color)
        axes[2].axhline(y=0, color='black', linestyle='-', linewidth=0.5)
        axes[2].set_title('Cumulative Returns (%)', fontsize=12, fontweight='bold')
        axes[2].set_xlabel('Date', fontsize=10)
        axes[2].set_ylabel('Cumulative Return (%)', fontsize=10)
        axes[2].grid(True, alpha=0.3, linestyle='--')
        axes[2].xaxis.set_major_formatter(mdates.DateFormatter('%b %d'))
        axes[2].tick_params(axis='x', rotation=45)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Chart saved to: {save_path}")

        return fig

    def create_summary_chart(
        self,
        title: str = "Gold Returns Summary",
        figsize: Tuple[int, int] = (12, 6),
        save_path: Optional[str] = None
    ) -> plt.Figure:
        """
        Create a summary chart with price and cumulative returns

        Args:
            title: Main title for the chart
            figsize: Figure size as (width, height)
            save_path: Optional path to save the figure

        Returns:
            matplotlib Figure object
        """
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize)
        fig.suptitle(title, fontsize=16, fontweight='bold')

        # Left: Gold Price
        ax1.plot(self.data.index, self.data['Close'], linewidth=2, color='gold', marker='o', markersize=3)
        ax1.set_title('Gold Price (USD)', fontsize=12, fontweight='bold')
        ax1.set_xlabel('Date', fontsize=10)
        ax1.set_ylabel('Price ($)', fontsize=10)
        ax1.grid(True, alpha=0.3, linestyle='--')
        ax1.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
        ax1.tick_params(axis='x', rotation=45)

        # Right: Cumulative Returns
        color = 'green' if self.data['Cumulative_Returns'].iloc[-1] >= 0 else 'red'
        ax2.plot(self.data.index, self.data['Cumulative_Returns'], linewidth=2, color=color, marker='o', markersize=3)
        ax2.fill_between(self.data.index, self.data['Cumulative_Returns'], 0, alpha=0.3, color=color)
        ax2.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
        ax2.set_title('Cumulative Returns (%)', fontsize=12, fontweight='bold')
        ax2.set_xlabel('Date', fontsize=10)
        ax2.set_ylabel('Return (%)', fontsize=10)
        ax2.grid(True, alpha=0.3, linestyle='--')
        ax2.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
        ax2.tick_params(axis='x', rotation=45)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Chart saved to: {save_path}")

        return fig

    def print_statistics(self, stats: dict):
        """
        Print formatted statistics

        Args:
            stats: Dictionary of statistics from GoldDataFetcher.get_summary_stats()
        """
        print("\n" + "=" * 60)
        print("GOLD RETURNS STATISTICS")
        print("=" * 60)
        print(f"Starting Price:        ${stats['start_price']:.2f}")
        print(f"Ending Price:          ${stats['end_price']:.2f}")
        print(f"Total Return:          {stats['total_return']:.2f}%")
        print(f"Mean Daily Return:     {stats['mean_daily_return']:.4f}%")
        print(f"Volatility (Std Dev):  {stats['volatility']:.4f}%")
        print(f"Best Day:              {stats['best_day'].strftime('%Y-%m-%d')} ({stats['max_daily_gain']:.2f}%)")
        print(f"Worst Day:             {stats['worst_day'].strftime('%Y-%m-%d')} ({stats['max_daily_loss']:.2f}%)")
        print("=" * 60 + "\n")
