"""
SalesDash Project
Author: Om Misalkar

Description:
This project analyzes sales data and generates insights such as total sales,
sales by product, and regional performance.

Time Complexity: O(n)
Space Complexity: O(n)
"""

import pandas as pd

df = pd.read_csv('sales_data.csv')

print("=== SALES ANALYSIS ===")

# Total Sales
total_sales = df['Sales'].sum()
print("\nTotal Sales:", total_sales)

# Sales by Product
product_sales = df.groupby('Product')['Sales'].sum()
print("\nSales by Product:\n", product_sales)

# Sales by Region
region_sales = df.groupby('Region')['Sales'].sum()
print("\nSales by Region:\n", region_sales)
