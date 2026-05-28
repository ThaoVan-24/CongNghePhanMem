"""
Module: main.py
Purpose: Main orchestration and reporting for BI Revenue Analysis System
Author: AI Data Analyst
Date: 2026

Main system execution flow:
1. Generate sample data
2. Load and preprocess data
3. Perform business intelligence analysis
4. Create visualizations
5. Generate executive report
"""

import os
import sys
from datetime import datetime
from textwrap import wrap

# Import custom modules
from data_generator import SalesDataGenerator
from data_loader import DataLoader
from analyzer import RevenueAnalyzer
from visualization import DashboardVisualizer


class ReportGenerator:
    """Generate executive report from analysis results"""
    
    def __init__(self, analyzer, output_dir):
        """
        Initialize report generator
        
        Args:
            analyzer (RevenueAnalyzer): Analyzer object with results
            output_dir (str): Directory to save report
        """
        self.analyzer = analyzer
        self.output_dir = output_dir
        self.df = analyzer.df
    
    def generate_report(self, report_path):
        """
        Generate comprehensive business intelligence report
        
        Args:
            report_path (str): Path to save report file
        """
        
        report_content = self._build_report_content()
        
        # Write report to file
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report_content)
        
        print(f"\n✓ Report generated: {report_path}\n")
        print(report_content)
    
    def _build_report_content(self):
        """Build complete report content"""
        
        content = []
        
        # Header
        content.append("="*80)
        content.append("BUSINESS INTELLIGENCE REVENUE ANALYSIS REPORT")
        content.append("="*80)
        content.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        content.append(f"Period: {self.df['Order_Date'].min().date()} to {self.df['Order_Date'].max().date()}")
        content.append("")
        
        # Executive Summary
        content.append("="*80)
        content.append("1. EXECUTIVE SUMMARY - KEY PERFORMANCE INDICATORS (KPIs)")
        content.append("="*80)
        
        total_rev = self.analyzer.total_revenue()
        total_orders = len(self.df)
        total_customers = self.df['Customer_ID'].nunique()
        avg_order_value = self.df['Revenue'].mean()
        
        content.append(f"\n  Total Revenue:        {total_rev:>20,.0f} VND")
        content.append(f"  Total Orders:         {total_orders:>20,}")
        content.append(f"  Unique Customers:     {total_customers:>20,}")
        content.append(f"  Average Order Value:  {avg_order_value:>20,.0f} VND")
        content.append(f"  Revenue per Customer: {total_rev/total_customers:>20,.0f} VND")
        content.append("")
        
        # Top Products by Revenue
        content.append("="*80)
        content.append("2. TOP 3 PRODUCTS BY REVENUE")
        content.append("="*80)
        
        top_products = self.analyzer.top_products_by_revenue(top_n=3)
        content.append("\n  Rank  Product Name          Revenue (VND)        Share (%)")
        content.append("  " + "-"*76)
        
        for idx, row in top_products.iterrows():
            content.append(f"  {idx+1:<4}  {row['Product_Name']:<20}  {row['Total_Revenue']:>15,.0f}  {row['Percentage']:>8.2f}%")
        content.append("")
        
        # Top Products by Quantity
        content.append("="*80)
        content.append("3. TOP 3 PRODUCTS BY QUANTITY SOLD")
        content.append("="*80)
        
        top_qty = self.analyzer.top_products_by_quantity(top_n=3)
        content.append("\n  Rank  Product Name          Quantity Sold")
        content.append("  " + "-"*48)
        
        for idx, row in top_qty.iterrows():
            content.append(f"  {idx+1:<4}  {row['Product_Name']:<20}  {row['Total_Quantity']:>10,}")
        content.append("")
        
        # VIP Customers
        content.append("="*80)
        content.append("4. VIP CUSTOMERS (Top 5%)")
        content.append("="*80)
        
        vip_cust = self.analyzer.vip_customers()
        content.append(f"\n  Total VIP Customers: {len(vip_cust)}")
        content.append("  Top 10 VIP Customers:")
        content.append("\n  Rank  Customer ID    Total Spending (VND)")
        content.append("  " + "-"*54)
        
        for idx, row in vip_cust.head(10).iterrows():
            content.append(f"  {row['Rank']:<4}  {row['Customer_ID']:>10}    {row['Total_Spending']:>15,.0f}")
        content.append("")
        
        # Sales Channel Analysis
        content.append("="*80)
        content.append("5. SALES CHANNEL ANALYSIS")
        content.append("="*80)
        
        channel = self.analyzer.sales_channel_ratio()
        content.append("\n  Channel    Revenue (VND)       Share (%)")
        content.append("  " + "-"*54)
        
        for idx, row in channel.iterrows():
            content.append(f"  {row['Channel']:<10} {row['Revenue']:>15,.0f}  {row['Percentage']:>10.2f}%")
        content.append("")
        
        # City Analysis
        content.append("="*80)
        content.append("6. REVENUE BY CITY")
        content.append("="*80)
        
        city_rev = self.analyzer.city_revenue()
        content.append("\n  City              Revenue (VND)       Share (%)")
        content.append("  " + "-"*60)
        
        for idx, row in city_rev.iterrows():
            content.append(f"  {row['City']:<15} {row['Revenue']:>15,.0f}  {row['Percentage']:>10.2f}%")
        content.append("")
        
        # Monthly Trend
        content.append("="*80)
        content.append("7. MONTHLY REVENUE TREND")
        content.append("="*80)
        
        monthly = self.analyzer.monthly_revenue()
        content.append("\n  Month       Revenue (VND)")
        content.append("  " + "-"*40)
        
        for idx, row in monthly.iterrows():
            content.append(f"  {row['Month']:<12} {row['Revenue']:>15,.0f}")
        content.append("")
        
        # Business Insights & Recommendations
        content.append("="*80)
        content.append("8. BUSINESS INSIGHTS & STRATEGIC RECOMMENDATIONS")
        content.append("="*80)
        
        insights = self._generate_insights()
        content.append("\n" + insights + "\n")
        
        content.append("="*80)
        content.append("END OF REPORT")
        content.append("="*80)
        
        return "\n".join(content)
    
    def _generate_insights(self):
        """Generate business insights and recommendations"""
        
        # Get data for analysis
        channel = self.analyzer.sales_channel_ratio()
        city_rev = self.analyzer.city_revenue()
        monthly = self.analyzer.monthly_revenue()
        
        online_ratio = channel[channel['Channel'] == 'Online']['Percentage'].values[0]
        top_city = city_rev.iloc[0]['City']
        top_city_pct = city_rev.iloc[0]['Percentage']
        
        # Determine trend
        if len(monthly) >= 2:
            recent_growth = ((monthly.iloc[-1]['Revenue'] - monthly.iloc[-2]['Revenue']) 
                           / monthly.iloc[-2]['Revenue'] * 100)
        else:
            recent_growth = 0
        
        insights = f"""
STRATEGIC ANALYSIS FROM BUSINESS INTELLIGENCE PERSPECTIVE:

1. DIGITAL TRANSFORMATION INSIGHTS:
   • Online channel represents {online_ratio:.1f}% of total revenue
   • The company's digital presence is {'strong' if online_ratio >= 50 else 'developing'}.
   • Recommendation: {'Optimize' if online_ratio >= 50 else 'Accelerate'} digital strategy investment.

2. GEOGRAPHIC MARKET CONCENTRATION:
   • {top_city} is the dominant market with {top_city_pct:.1f}% of total revenue
   • Market concentration indicates {'healthy geographic diversity' if top_city_pct < 30 else 'high dependency on key markets'}
   • Recommendation: {'Expand into emerging markets' if top_city_pct >= 30 else 'Maintain balanced portfolio'}

3. REVENUE TREND:
   • Monthly growth rate (recent): {recent_growth:+.1f}%
   • Trend direction: {'Positive growth momentum' if recent_growth > 0 else 'Declining trend - intervention needed'}
   • Recommendation: {'Capitalize on growth trajectory' if recent_growth > 0 else 'Review pricing and promotional strategies'}

4. CUSTOMER SEGMENTATION:
   • VIP customers (top 5%) provide significant value concentration
   • CRM initiatives should prioritize VIP customer retention and satisfaction

5. PRODUCT PORTFOLIO:
   • Review product mix performance regularly
   • Consider bundling high-revenue products with volume drivers

EXECUTIVE DECISION SUPPORT:
→ Focus on optimizing the {'Online' if online_ratio > 50 else 'Offline'} channel for maximum ROI
→ Develop market expansion strategy for underperforming cities
→ Implement predictive analytics to forecast seasonal variations
"""
        
        return insights.strip()


def main():
    """
    Main execution function
    Orchestrates entire BI Revenue Analysis workflow
    """
    
    # Get project directories
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    
    data_dir = os.path.join(project_root, 'data')
    output_dir = os.path.join(project_root, 'output')
    csv_path = os.path.join(data_dir, 'sales_data.csv')
    report_path = os.path.join(output_dir, 'report.txt')
    
    print("\n" + "="*80)
    print("MINI BUSINESS INTELLIGENCE SYSTEM - REVENUE ANALYSIS")
    print("="*80 + "\n")
    
    try:
        # Step 1: Generate Data
        print("STEP 1: Generating Sales Data...")
        print("-" * 80)
        if not os.path.exists(csv_path):
            generator = SalesDataGenerator(record_count=1500)
            generator.save_to_csv(csv_path)
        else:
            print(f"✓ Sales data already exists: {csv_path}\n")
        
        # Step 2: Load Data
        print("\nSTEP 2: Loading Data...")
        print("-" * 80)
        df = DataLoader.load_data(csv_path)
        
        # Step 3: Analyze Data
        print("\nSTEP 3: Performing BI Analysis...")
        print("-" * 80)
        analyzer = RevenueAnalyzer(df)
        print("✓ Analysis completed successfully!\n")
        
        # Step 4: Create Visualizations
        print("\nSTEP 4: Creating Dashboard Visualizations...")
        print("-" * 80)
        visualizer = DashboardVisualizer(analyzer, output_dir)
        visualizer.create_all_visualizations()
        
        # Step 5: Generate Report
        print("\nSTEP 5: Generating Executive Report...")
        print("-" * 80)
        report_gen = ReportGenerator(analyzer, output_dir)
        report_gen.generate_report(report_path)
        
        # Final Summary
        print("\n" + "="*80)
        print("PROJECT COMPLETION SUMMARY")
        print("="*80)
        print(f"\n✓ Data File:        {csv_path}")
        print(f"✓ Visualization 1:  {os.path.join(output_dir, 'pie_chart.png')}")
        print(f"✓ Visualization 2:  {os.path.join(output_dir, 'line_chart.png')}")
        print(f"✓ Visualization 3:  {os.path.join(output_dir, 'bar_chart.png')}")
        print(f"✓ Report File:      {report_path}")
        print("\n✓ ALL TASKS COMPLETED SUCCESSFULLY!")
        print("="*80 + "\n")
        
    except Exception as e:
        print(f"\n✗ ERROR: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
