"""Sinh dữ liệu bán hàng ngẫu nhiên và xuất CSV"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os


class SalesDataGenerator:
    """Sinh dữ liệu bán hàng"""
    
    def __init__(self, record_count=1500, seed=42):
        self.record_count = record_count
        np.random.seed(seed)
        
        self.products = [
            'iPhone 15', 'MacBook M3', 'AirPods Pro', 'iPad Air',
            'Apple Watch', 'Samsung Galaxy S24', 'Dell XPS 13',
            'Sony WH-1000XM5', 'Google Pixel 8', 'Surface Pro 10'
        ]
        
        self.cities = [
            'Hà Nội', 'TP. Hồ Chí Minh', 'Đà Nẵng', 'Hải Phòng',
            'Cần Thơ', 'Bình Dương', 'Đồng Nai', 'Hà Tĩnh'
        ]
        
        self.channels = ['Online', 'Offline']
        
    def generate_order_id(self, index):
        return f"ORD-{datetime.now().year}-{index:06d}"
    
    def generate_random_dates(self):
        end_date = datetime.now()
        start_date = end_date - timedelta(days=365)
        
        random_days = np.random.randint(0, 365, self.record_count)
        dates = [start_date + timedelta(days=int(d)) for d in random_days]
        
        return dates
    
    def generate_data(self):
        dates = self.generate_random_dates()
        data = {
            'Order_ID': [self.generate_order_id(i) for i in range(self.record_count)],
            'Order_Date': dates,
            'Customer_ID': np.random.randint(1000, 9999, self.record_count),
            'Product_Name': np.random.choice(self.products, self.record_count),
            'Quantity': np.random.randint(1, 10, self.record_count),
            'Price': np.round(np.random.exponential(scale=3000000, size=self.record_count) 
                             + 500000, 0).astype(int),
            'Sales_Channel': np.random.choice(self.channels, self.record_count),
            'City': np.random.choice(self.cities, self.record_count)
        }
        
        df = pd.DataFrame(data)
        df['Order_Date'] = pd.to_datetime(df['Order_Date']).dt.strftime('%Y-%m-%d')
        return df
    
    def save_to_csv(self, filepath):
        df = self.generate_data()
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        df.to_csv(filepath, index=False, encoding='utf-8')
        print(f"✓ Dữ liệu được sinh thành công: {filepath}")
        print(f"  - Tổng bản ghi: {len(df)}")
        print(f"  - Khoảng ngày: {df['Order_Date'].min()} đến {df['Order_Date'].max()}")
        return df

def main():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    csv_path = os.path.join(project_root, 'data', 'sales_data.csv')
    generator = SalesDataGenerator(record_count=1500)
    generator.save_to_csv(csv_path)


if __name__ == '__main__':
    main()
