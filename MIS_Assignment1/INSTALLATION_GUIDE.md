# 📖 INSTALLATION & USAGE GUIDE

## System Requirements

- **OS:** Windows, Linux, or macOS
- **Python:** 3.8 or higher
- **RAM:** Minimum 2GB (4GB recommended)
- **Disk Space:** ~500MB for dependencies + data

---

## STEP-BY-STEP INSTALLATION

### Step 1: Navigate to Project

**Windows (PowerShell):**
```powershell
cd d:\CNPM\MIS_Assignment1
```

**Linux/macOS (Terminal):**
```bash
cd ~/CNPM/MIS_Assignment1
```

### Step 2: Create Virtual Environment (Recommended)

**Windows:**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Packages installed:**
- pandas==2.1.3
- numpy==1.26.2
- matplotlib==3.8.2
- seaborn==0.13.0

### Step 4: Verify Installation

```bash
python -c "import pandas, numpy, matplotlib, seaborn; print('✓ All packages installed successfully!')"
```

---

## RUNNING THE PROJECT

### Method 1: Run Complete Pipeline (Recommended)

```bash
cd src
python main.py
```

**Output will show:**
```
================================================================================
MINI BUSINESS INTELLIGENCE SYSTEM - REVENUE ANALYSIS
================================================================================

STEP 1: Generating Sales Data...
✓ Sales data generated successfully
  - Total records: 1500
  - Date range: 2025-05-23 to 2026-05-22

STEP 2: Loading Data...
✓ Data loaded successfully

STEP 3: Performing BI Analysis...
✓ Analysis completed successfully!

STEP 4: Creating Dashboard Visualizations...
✓ Pie chart saved
✓ Line chart saved
✓ Bar chart saved

STEP 5: Generating Executive Report...
✓ Report generated

================================================================================
PROJECT COMPLETION SUMMARY
================================================================================
✓ ALL TASKS COMPLETED SUCCESSFULLY!
```

### Method 2: Run Individual Modules

**Generate Data Only:**
```bash
cd src
python data_generator.py
```

**Load Data Only:**
```bash
cd src
python data_loader.py
```

**Perform Analysis Only:**
```bash
cd src
python analyzer.py
```

**Create Visualizations Only:**
```bash
cd src
python visualization.py
```

---

## EXPECTED OUTPUT FILES

After running `python main.py`, you'll get:

```
MIS_Assignment1/
├── data/
│   └── sales_data.csv              ← Generated data (1,500 rows)
├── output/
│   ├── pie_chart.png               ← Online/Offline split
│   ├── line_chart.png              ← Monthly trend
│   ├── bar_chart.png               ← City breakdown
│   └── report.txt                  ← Executive report
└── src/
    └── (all .py files)
```

---

## USING THE MODULES IN YOUR CODE

### Example 1: Generate Custom Data

```python
from data_generator import SalesDataGenerator
import os

# Generate 2000 records instead of 1500
generator = SalesDataGenerator(record_count=2000, seed=42)

# Save to file
csv_path = 'data/sales_data_custom.csv'
df = generator.save_to_csv(csv_path)

print(f"Generated {len(df)} records")
```

### Example 2: Load and Analyze Data

```python
from data_loader import DataLoader
from analyzer import RevenueAnalyzer

# Load data
df = DataLoader.load_data('data/sales_data.csv')

# Create analyzer
analyzer = RevenueAnalyzer(df)

# Get total revenue
total = analyzer.total_revenue()
print(f"Total Revenue: {total:,.0f} VND")

# Get top products
top_products = analyzer.top_products_by_revenue(top_n=5)
print(top_products)
```

### Example 3: Get VIP Customers for Marketing

```python
from data_loader import DataLoader
from analyzer import RevenueAnalyzer

df = DataLoader.load_data('data/sales_data.csv')
analyzer = RevenueAnalyzer(df)

# Get VIP customers (top 5%)
vip = analyzer.vip_customers(percentile=95)

# Export to CSV for CRM
vip.to_csv('vip_customers.csv', index=False)

print(f"Found {len(vip)} VIP customers")
print(vip.head(10))
```

### Example 4: Create Custom Visualization

```python
from data_loader import DataLoader
from analyzer import RevenueAnalyzer
from visualization import DashboardVisualizer

df = DataLoader.load_data('data/sales_data.csv')
analyzer = RevenueAnalyzer(df)

# Create visualizer for custom output folder
visualizer = DashboardVisualizer(analyzer, 'custom_output')

# Create only specific charts
visualizer.create_channel_pie_chart()
visualizer.create_monthly_line_chart()
visualizer.create_city_bar_chart()
```

### Example 5: Generate Custom Report

```python
from data_loader import DataLoader
from analyzer import RevenueAnalyzer
from main import ReportGenerator

df = DataLoader.load_data('data/sales_data.csv')
analyzer = RevenueAnalyzer(df)

# Generate custom report
report_gen = ReportGenerator(analyzer, 'output')
report_gen.generate_report('custom_report.txt')
```

---

## UNDERSTANDING THE DATA

### CSV Structure

Each row represents a sales transaction:

```
Order_ID,Order_Date,Customer_ID,Product_Name,Quantity,Price,Sales_Channel,City
ORD-2026-000000,2025-09-02,4810,Dell XPS 13,8,5406951,Online,Hải Phòng
ORD-2026-000001,2026-05-06,8206,Apple Watch,1,1116563,Online,Bình Dương
```

### Column Definitions

| Column | Type | Description | Example |
|--------|------|-------------|---------|
| Order_ID | String | Unique order identifier | ORD-2026-000000 |
| Order_Date | Date | Purchase date (YYYY-MM-DD) | 2025-09-02 |
| Customer_ID | Integer | Unique customer ID | 4810 |
| Product_Name | String | Product purchased | Dell XPS 13 |
| Quantity | Integer | Units ordered (≥1) | 8 |
| Price | Float | Unit price (VND) | 5406951 |
| Sales_Channel | String | Online or Offline | Online |
| City | String | Transaction city | Hải Phòng |

### Derived Column

During preprocessing, these columns are added:
- `Revenue` = Quantity × Price
- `Month` = Month extracted from Order_Date

---

## ANALYSIS OUTPUTS EXPLAINED

### Total Revenue
**Formula:** SUM(Quantity × Price for all transactions)
**Use:** Overall business performance metric

### Top Products by Revenue
**Formula:** GROUP BY Product_Name → SUM(Revenue) → SORT DESC
**Use:** Identify high-value products, stock allocation

### Top Products by Quantity
**Formula:** GROUP BY Product_Name → SUM(Quantity) → SORT DESC
**Use:** Identify volume drivers, inventory planning

### VIP Customers
**Formula:** GROUP BY Customer_ID → SUM(Revenue) → TOP 5%
**Use:** Customer segmentation, retention strategies

### Sales Channel Ratio
**Formula:** GROUP BY Channel → SUM(Revenue) / TOTAL(Revenue) × 100
**Use:** Omnichannel strategy evaluation

### Monthly Revenue
**Formula:** GROUP BY Month → SUM(Revenue)
**Use:** Seasonal trend analysis, forecasting

### City Revenue
**Formula:** GROUP BY City → SUM(Revenue) → SORT DESC
**Use:** Geographic performance, expansion planning

---

## COMMON TASKS

### Task 1: Get Monthly Report

```python
from data_loader import DataLoader
from analyzer import RevenueAnalyzer

df = DataLoader.load_data('data/sales_data.csv')
analyzer = RevenueAnalyzer(df)

# Get monthly revenue
monthly = analyzer.monthly_revenue()

# Filter specific month
april_2026 = monthly[monthly['Month'] == '2026-04']
print(april_2026)
```

### Task 2: Analyze Product Performance

```python
# Get top 10 products
top_10 = analyzer.top_products_by_revenue(top_n=10)

# Calculate market share
total = analyzer.total_revenue()
top_10['Market_Share_%'] = (top_10['Total_Revenue'] / total * 100)

print(top_10)
```

### Task 3: City Market Analysis

```python
city_data = analyzer.city_revenue()

# Find underperforming cities (< 12% revenue)
underperformers = city_data[city_data['Percentage'] < 12]
print("Markets to focus on:", underperformers['City'].tolist())

# Find high performers (> 13% revenue)
high_performers = city_data[city_data['Percentage'] > 13]
print("Strong markets:", high_performers['City'].tolist())
```

### Task 4: Customer Value Analysis

```python
vip = analyzer.vip_customers()

# Get VIP statistics
print(f"Total VIP customers: {len(vip)}")
print(f"Average VIP spending: {vip['Total_Spending'].mean():,.0f}")
print(f"Total VIP revenue: {vip['Total_Spending'].sum():,.0f}")
print(f"VIP % of total: {vip['Total_Spending'].sum() / analyzer.total_revenue() * 100:.1f}%")
```

### Task 5: Export Analysis Results

```python
# Export all analysis to Excel-friendly CSVs
analyzer.top_products_by_revenue().to_csv('top_products_revenue.csv', index=False)
analyzer.top_products_by_quantity().to_csv('top_products_qty.csv', index=False)
analyzer.vip_customers().to_csv('vip_customers.csv', index=False)
analyzer.sales_channel_ratio().to_csv('channels.csv', index=False)
analyzer.city_revenue().to_csv('cities.csv', index=False)
analyzer.monthly_revenue().to_csv('monthly.csv', index=False)

print("✓ All analysis exported to CSV files")
```

---

## TROUBLESHOOTING

### Issue: "ModuleNotFoundError: No module named 'pandas'"

**Solution:**
```bash
pip install -r requirements.txt
# or specific package
pip install pandas==2.1.3
```

### Issue: "FileNotFoundError: CSV file not found"

**Solution:**
Make sure you're running from the correct directory:
```bash
cd d:\CNPM\MIS_Assignment1\src
python main.py
```

### Issue: Matplotlib not displaying charts

**Solution (Linux):**
```bash
sudo apt-get install python3-tk
pip install pyqt5
```

### Issue: Permission denied saving files

**Solution:**
Check folder permissions:
```bash
# Windows - Run PowerShell as Administrator
# Linux - Use sudo or fix folder ownership
chmod 755 output/
```

### Issue: Very slow execution

**Solution:**
- Close other applications
- Reduce record count in data_generator.py
- Check system RAM usage

---

## PERFORMANCE TIPS

### Optimize Data Loading

```python
# Specify dtypes to load faster
dtype_dict = {
    'Order_ID': 'object',
    'Customer_ID': 'int32',
    'Quantity': 'int16',
    'Price': 'float32'
}
df = pd.read_csv('sales_data.csv', dtype=dtype_dict)
```

### Batch Multiple Analyses

```python
# Run all analyses at once
summary = analyzer.generate_summary()

# Access all results
revenue = summary['total_revenue']
top_products = summary['top_products_revenue']
vip = summary['vip_customers']
# ...etc
```

### Export Multiple Formats

```python
# Export to different formats
df.to_csv('data.csv')
df.to_excel('data.xlsx')
df.to_json('data.json')
```

---

## BEST PRACTICES

✅ **Do:**
- Always activate virtual environment before running
- Keep requirements.txt updated when adding packages
- Use absolute paths for file operations
- Handle exceptions gracefully
- Add comments for complex logic

❌ **Don't:**
- Modify CSV headers
- Delete output folder during execution
- Run multiple instances simultaneously
- Change hardcoded date ranges without understanding impact
- Use different Python versions without re-installing packages

---

## GETTING HELP

### Check Documentation
- README.md - Project overview
- PROJECT_SUMMARY.md - Complete analysis
- Docstrings - `help(RevenueAnalyzer)`

### Debug Mode

```python
# Add debugging prints
import logging
logging.basicConfig(level=logging.DEBUG)

# Or use pdb
import pdb; pdb.set_trace()
```

### Verify Environment

```python
import sys
print(f"Python: {sys.version}")

import pandas
print(f"Pandas: {pandas.__version__}")

import numpy
print(f"NumPy: {numpy.__version__}")

import matplotlib
print(f"Matplotlib: {matplotlib.__version__}")
```

---

## NEXT STEPS

1. **Explore the Code:** Read through each .py file to understand the architecture
2. **Modify Data:** Change record count, product names, cities
3. **Create Custom Reports:** Extend ReportGenerator class
4. **Add Features:** Implement additional analysis functions
5. **Scale Up:** Test with larger datasets (10,000+ records)

---

**Last Updated:** May 23, 2026
**Python Version:** 3.8+
**Status:** Production Ready ✅

