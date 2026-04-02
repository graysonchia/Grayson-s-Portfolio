import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales_data.csv")

print("=== FIRST 5 ROWS ===")
print(df.head())

# Convert date column
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Create Month column
df['Month'] = df['Order Date'].dt.to_period('M')

# -------------------------------
# Total Revenue
# -------------------------------
total_revenue = df['Sales'].sum()
print("\nTotal Revenue:", total_revenue)

# -------------------------------
# Top Products
# -------------------------------
top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False)
print("\nTop Products:\n", top_products)

# -------------------------------
# Sales by Region
# -------------------------------
region_sales = df.groupby('Region')['Sales'].sum()
print("\nSales by Region:\n", region_sales)

# -------------------------------
# Monthly Sales Trend
# -------------------------------
monthly_sales = df.groupby('Month')['Sales'].sum()

# Plot graph
monthly_sales.plot(kind='line', marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid()
plt.show()