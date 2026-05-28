"""
Module: visualization.py
Purpose: Create and save business intelligence visualizations
Author: AI Data Analyst
Date: 2026
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime


class DashboardVisualizer:
    """Create business intelligence dashboard visualizations"""
    
    def __init__(self, analyzer, output_dir):
        """
        Initialize visualizer
        
        Args:
            analyzer (RevenueAnalyzer): Initialized analyzer object
            output_dir (str): Directory to save output files
        """
        self.analyzer = analyzer
        self.output_dir = output_dir
        
        # Create output directory if not exists
        os.makedirs(output_dir, exist_ok=True)
        
        # Set style for professional appearance
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (12, 7)
        plt.rcParams['font.size'] = 10
        plt.rcParams['axes.labelsize'] = 11
        plt.rcParams['axes.titlesize'] = 13
        plt.rcParams['xtick.labelsize'] = 9
        plt.rcParams['ytick.labelsize'] = 9
    
    def create_channel_pie_chart(self):
        """Create pie chart for Online vs Offline revenue ratio"""
        
        channel_data = self.analyzer.sales_channel_ratio()
        
        fig, ax = plt.subplots(figsize=(10, 7))
        
        colors = ['#FF6B6B', '#4ECDC4']
        wedges, texts, autotexts = ax.pie(
            channel_data['Revenue'],
            labels=channel_data['Channel'],
            autopct='%1.1f%%',
            colors=colors,
            startangle=90,
            textprops={'fontsize': 12, 'weight': 'bold'}
        )
        
        # Enhance text
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontsize(12)
            autotext.set_weight('bold')
        
        ax.set_title('Revenue Distribution by Sales Channel\n(Online vs Offline)', 
                     fontsize=14, weight='bold', pad=20)
        
        # Add legend with revenue values
        legend_labels = [f"{ch}: {rev:,.0f} VND ({pct:.1f}%)" 
                        for ch, rev, pct in zip(channel_data['Channel'], 
                                               channel_data['Revenue'],
                                               channel_data['Percentage'])]
        ax.legend(legend_labels, loc='upper right', bbox_to_anchor=(1.15, 1))
        
        filepath = os.path.join(self.output_dir, 'pie_chart.png')
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        print(f"✓ Pie chart saved: {filepath}")
        plt.close()
    
    def create_monthly_line_chart(self):
        """Create line chart for monthly revenue trend"""
        
        monthly_data = self.analyzer.monthly_revenue()
        
        fig, ax = plt.subplots(figsize=(14, 7))
        
        # Plot line
        ax.plot(range(len(monthly_data)), monthly_data['Revenue'], 
                marker='o', linewidth=2.5, markersize=8, color='#3498db', label='Monthly Revenue')
        
        # Add grid
        ax.grid(True, alpha=0.3, linestyle='--')
        
        # Formatting
        ax.set_xlabel('Month', fontsize=12, weight='bold')
        ax.set_ylabel('Revenue (VND)', fontsize=12, weight='bold')
        ax.set_title('Monthly Revenue Trend Analysis', fontsize=14, weight='bold', pad=20)
        
        # Format y-axis as currency
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x/1e9:.1f}B'))
        
        # Set x-axis labels
        x_labels = [m[:7] for m in monthly_data['Month'].values]  # YYYY-MM format
        ax.set_xticks(range(len(monthly_data)))
        ax.set_xticklabels(x_labels, rotation=45, ha='right')
        
        # Add values on points
        for i, (x, y) in enumerate(zip(range(len(monthly_data)), monthly_data['Revenue'])):
            ax.annotate(f'{y/1e9:.1f}B', (x, y), textcoords="offset points", 
                       xytext=(0,10), ha='center', fontsize=9)
        
        ax.legend(loc='upper left', fontsize=10)
        
        filepath = os.path.join(self.output_dir, 'line_chart.png')
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        print(f"✓ Line chart saved: {filepath}")
        plt.close()
    
    def create_city_bar_chart(self):
        """Create bar chart for city revenue comparison"""
        
        city_data = self.analyzer.city_revenue()
        
        fig, ax = plt.subplots(figsize=(12, 7))
        
        # Create bar chart
        bars = ax.barh(city_data['City'], city_data['Revenue'], color='#2ECC71', alpha=0.8)
        
        # Add value labels on bars
        for i, (bar, value) in enumerate(zip(bars, city_data['Revenue'])):
            ax.text(value, bar.get_y() + bar.get_height()/2, 
                   f' {value/1e9:.1f}B', va='center', fontsize=10, weight='bold')
        
        # Formatting
        ax.set_xlabel('Revenue (VND)', fontsize=12, weight='bold')
        ax.set_ylabel('City', fontsize=12, weight='bold')
        ax.set_title('Revenue by City (Highest to Lowest)', fontsize=14, weight='bold', pad=20)
        
        # Format x-axis as currency
        ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x/1e9:.1f}B'))
        
        ax.grid(True, axis='x', alpha=0.3, linestyle='--')
        
        filepath = os.path.join(self.output_dir, 'bar_chart.png')
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        print(f"✓ Bar chart saved: {filepath}")
        plt.close()
    
    def create_all_visualizations(self):
        """Create and save all dashboard visualizations"""
        
        print("\n" + "="*60)
        print("CREATING VISUALIZATIONS")
        print("="*60 + "\n")
        
        self.create_channel_pie_chart()
        self.create_monthly_line_chart()
        self.create_city_bar_chart()
        
        print("\n✓ All visualizations completed successfully!")


def main():
    """Main execution for visualization"""
    from data_loader import DataLoader
    from analyzer import RevenueAnalyzer
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    csv_path = os.path.join(project_root, 'data', 'sales_data.csv')
    output_dir = os.path.join(project_root, 'output')
    
    # Load and analyze data
    df = DataLoader.load_data(csv_path)
    analyzer = RevenueAnalyzer(df)
    
    # Create visualizations
    visualizer = DashboardVisualizer(analyzer, output_dir)
    visualizer.create_all_visualizations()


if __name__ == '__main__':
    main()
