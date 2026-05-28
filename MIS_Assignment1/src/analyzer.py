"""
Module: analyzer.py
Purpose: Business Intelligence analysis functions
Author: AI Data Analyst
Date: 2026
"""

import pandas as pd
import numpy as np


class RevenueAnalyzer:
    """Perform Business Intelligence analysis on sales data"""
    
    def __init__(self, df):
        """
        Initialize analyzer
        
        Args:
            df (pd.DataFrame): Sales dataframe with Revenue column
        """
        self.df = df
        self.total_rev = self.total_revenue()
    
    def total_revenue(self):
        """
        Calculate total revenue
        
        Returns:
            float: Total revenue amount
        """
        return self.df['Revenue'].sum()
    
    def top_products_by_revenue(self, top_n=3):
        """
        Get top N products by total revenue
        
        Args:
            top_n (int): Number of top products to return (default: 3)
            
        Returns:
            pd.DataFrame: DataFrame with columns [Product_Name, Total_Revenue, Percentage]
        """
        product_revenue = self.df.groupby('Product_Name')['Revenue'].sum().sort_values(ascending=False)
        top_products = product_revenue.head(top_n)
        
        result = pd.DataFrame({
            'Product_Name': top_products.index,
            'Total_Revenue': top_products.values,
            'Percentage': (top_products.values / self.total_rev * 100)
        }).reset_index(drop=True)
        
        return result
    
    def top_products_by_quantity(self, top_n=3):
        """
        Get top N products by total quantity sold
        
        Args:
            top_n (int): Number of top products to return (default: 3)
            
        Returns:
            pd.DataFrame: DataFrame with columns [Product_Name, Total_Quantity]
        """
        product_qty = self.df.groupby('Product_Name')['Quantity'].sum().sort_values(ascending=False)
        top_products = product_qty.head(top_n)
        
        result = pd.DataFrame({
            'Product_Name': top_products.index,
            'Total_Quantity': top_products.values
        }).reset_index(drop=True)
        
        return result
    
    def vip_customers(self, percentile=95):
        """
        Identify VIP customers (Top 5% by spending)
        
        Args:
            percentile (int): Percentile threshold (default: 95 = top 5%)
            
        Returns:
            pd.DataFrame: DataFrame with columns [Customer_ID, Total_Spending, Rank]
        """
        customer_spending = self.df.groupby('Customer_ID')['Revenue'].sum().sort_values(ascending=False)
        
        # Calculate 95th percentile (top 5%)
        threshold = customer_spending.quantile((100 - (100 - percentile)) / 100)
        vip_customers_df = customer_spending[customer_spending >= threshold]
        
        result = pd.DataFrame({
            'Customer_ID': vip_customers_df.index,
            'Total_Spending': vip_customers_df.values,
            'Rank': range(1, len(vip_customers_df) + 1)
        })
        
        return result
    
    def sales_channel_ratio(self):
        """
        Calculate revenue ratio by sales channel (Online vs Offline)
        
        Returns:
            pd.DataFrame: DataFrame with columns [Channel, Revenue, Percentage]
        """
        channel_revenue = self.df.groupby('Sales_Channel')['Revenue'].sum()
        
        result = pd.DataFrame({
            'Channel': channel_revenue.index,
            'Revenue': channel_revenue.values,
            'Percentage': (channel_revenue.values / self.total_rev * 100)
        }).reset_index(drop=True)
        
        result = result.sort_values('Revenue', ascending=False)
        
        return result
    
    def monthly_revenue(self):
        """
        Calculate monthly revenue trend
        
        Returns:
            pd.DataFrame: DataFrame with columns [Month, Revenue]
        """
        monthly_rev = self.df.groupby('Month')['Revenue'].sum().reset_index()
        monthly_rev.columns = ['Month', 'Revenue']
        monthly_rev['Month'] = monthly_rev['Month'].astype(str)
        
        return monthly_rev.sort_values('Month')
    
    def city_revenue(self):
        """
        Calculate revenue by city
        
        Returns:
            pd.DataFrame: DataFrame with columns [City, Revenue, Percentage]
        """
        city_rev = self.df.groupby('City')['Revenue'].sum().sort_values(ascending=False)
        
        result = pd.DataFrame({
            'City': city_rev.index,
            'Revenue': city_rev.values,
            'Percentage': (city_rev.values / self.total_rev * 100)
        }).reset_index(drop=True)
        
        return result
    
    def generate_summary(self):
        """
        Generate complete analysis summary
        
        Returns:
            dict: Dictionary containing all analysis results
        """
        summary = {
            'total_revenue': self.total_revenue(),
            'total_orders': len(self.df),
            'total_customers': self.df['Customer_ID'].nunique(),
            'avg_order_value': self.df['Revenue'].mean(),
            'top_products_revenue': self.top_products_by_revenue(),
            'top_products_qty': self.top_products_by_quantity(),
            'vip_customers': self.vip_customers(),
            'channel_ratio': self.sales_channel_ratio(),
            'monthly_revenue': self.monthly_revenue(),
            'city_revenue': self.city_revenue()
        }
        
        return summary


def main():
    """Main execution for analysis"""
    from data_loader import DataLoader
    import os
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    csv_path = os.path.join(project_root, 'data', 'sales_data.csv')
    
    df = DataLoader.load_data(csv_path)
    analyzer = RevenueAnalyzer(df)
    
    print("\n" + "="*60)
    print("BUSINESS INTELLIGENCE ANALYSIS")
    print("="*60)
    
    print(f"\n1. TOTAL REVENUE: {analyzer.total_revenue():,.0f} VND")
    
    print("\n2. TOP 3 PRODUCTS BY REVENUE:")
    print(analyzer.top_products_by_revenue())
    
    print("\n3. TOP 3 PRODUCTS BY QUANTITY:")
    print(analyzer.top_products_by_quantity())
    
    print("\n4. VIP CUSTOMERS (Top 5%):")
    print(analyzer.vip_customers().head(10))
    
    print("\n5. REVENUE BY SALES CHANNEL:")
    print(analyzer.sales_channel_ratio())
    
    print("\n6. MONTHLY REVENUE TREND:")
    print(analyzer.monthly_revenue())
    
    print("\n7. REVENUE BY CITY:")
    print(analyzer.city_revenue())


if __name__ == '__main__':
    main()
