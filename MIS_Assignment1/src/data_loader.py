"""Tải và xử lý dữ liệu bán hàng"""

import pandas as pd
import os


class DataLoader:
    @staticmethod
    def load_data(filepath):
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Không tìm thấy file: {filepath}")
        
        try:
            df = pd.read_csv(filepath, encoding='utf-8')
            print(f"✓ Tải dữ liệu thành công: {filepath}")
            print(f"  - Tổng dòng: {len(df)}")
            print(f"  - Tổng cột: {len(df.columns)}")
        except Exception as e:
            raise ValueError(f"Lỗi đọc file CSV: {str(e)}")
        
        df = DataLoader._preprocess(df)
        return df
    
    @staticmethod
    def _preprocess(df):
        df['Order_Date'] = pd.to_datetime(df['Order_Date'])
        
        required_columns = ['Order_ID', 'Order_Date', 'Customer_ID', 'Product_Name',
                          'Quantity', 'Price', 'Sales_Channel', 'City']
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            raise ValueError(f"Thiếu cột: {missing_columns}")
        
        df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce').astype(int)
        df['Price'] = pd.to_numeric(df['Price'], errors='coerce').astype(float)
        df['Customer_ID'] = pd.to_numeric(df['Customer_ID'], errors='coerce').astype(int)
        
        initial_rows = len(df)
        df = df.dropna()
        removed_rows = initial_rows - len(df)
        if removed_rows > 0:
            print(f"  - Đã xóa {removed_rows} dòng không hợp lệ")
        
        df['Revenue'] = df['Quantity'] * df['Price']
        df['Month'] = df['Order_Date'].dt.to_period('M')
        df = df[(df['Price'] > 0) & (df['Quantity'] > 0)]
        
        print(f"✓ Xử lý dữ liệu hoàn thành:")
        print(f"  - Dòng hợp lệ: {len(df)}")
        print(f"  - Tiến bán hàng = Số lượng × Giá")
        print(f"  - Khoảng ngày: {df['Order_Date'].min().date()} đến {df['Order_Date'].max().date()}")
        return df


def main():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    csv_path = os.path.join(project_root, 'data', 'sales_data.csv')
    df = DataLoader.load_data(csv_path)
    print("\nMẫu dữ liệu (5 dòng đầu):")
    print(df.head())
    return df


if __name__ == '__main__':
    main()
