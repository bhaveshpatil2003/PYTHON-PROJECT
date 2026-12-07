
# ============================================================
# PROJECT: RETAIL SALES DATA ANALYSIS AND VISUALIZATION
# Tools: Python, Pandas, NumPy, Matplotlib, Seaborn
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ------------------------------------------------------------
# 1. LOAD DATASET DIRECTLY USING FILE PATH
# ------------------------------------------------------------

file_path = r"C:\\Users\\bhave\\Downloads\\Retail_Sales_Analysis_Dataset_15000_Rows.xlsx"

df = pd.read_excel(file_path)

print("RETAIL SALES DATA ANALYSIS")
print("=" * 50)

print(df)

# ------------------------------------------------------------
# 2. BASIC DATASET INFORMATION
# ------------------------------------------------------------

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# ------------------------------------------------------------
# 3. DATA CLEANING
# ------------------------------------------------------------

df = df.drop_duplicates().copy()

df["Order_Date"] = pd.to_datetime(
    df["Order_Date"], errors="coerce"
)

numeric_columns = [
    "Unit_Price", "Quantity", "Discount",
    "Sales", "Cost", "Profit"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Fill missing text values
text_columns = [
    "Region", "City", "Category", "Product",
    "Customer_Segment", "Sales_Channel", "Payment_Method"
]

for col in text_columns:
    df[col] = df[col].fillna("Unknown")

# Fill missing discounts with median
df["Discount"] = df["Discount"].fillna(
    df["Discount"].median()
)

# Remove rows missing essential data
df = df.dropna(
    subset=["Order_ID", "Order_Date", "Sales", "Cost", "Profit"]
)

# Create date columns
df["Year"] = df["Order_Date"].dt.year
df["Month"] = df["Order_Date"].dt.month
df["Year_Month"] = df["Order_Date"].dt.to_period("M").astype(str)

# Calculate profit margin
df["Profit_Margin"] = np.where(
    df["Sales"] != 0,
    df["Profit"] / df["Sales"] * 100,
    0
)

print("\nCleaned Dataset Shape:")
print(df.shape)

# ------------------------------------------------------------
# 4. KEY PERFORMANCE INDICATORS (KPIs)
# ------------------------------------------------------------

total_orders = df["Order_ID"].nunique()
total_sales = df["Sales"].sum()
total_cost = df["Cost"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales != 0 else 0
)

average_order_sales = df.groupby("Order_ID")["Sales"].sum().mean()

print("\nKEY PERFORMANCE INDICATORS")
print("=" * 50)
print("Total Orders:", total_orders)
print("Total Sales:", round(total_sales, 2))
print("Total Cost:", round(total_cost, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Quantity Sold:", total_quantity)
print("Average Sales per Order:", round(average_order_sales, 2))
print("Profit Margin:", round(profit_margin, 2), "%")

# ------------------------------------------------------------
# 5. GROUPBY ANALYSIS
# ------------------------------------------------------------

category_sales = df.groupby("Category")["Sales"].sum().sort_values(
    ascending=False
)

region_profit = df.groupby("Region")["Profit"].sum().sort_values(
    ascending=False
)

product_sales = df.groupby("Product")["Sales"].sum().sort_values(
    ascending=False
)

monthly_sales = df.groupby("Year_Month")["Sales"].sum()

segment_sales = df.groupby("Customer_Segment")["Sales"].sum()

channel_sales = df.groupby("Sales_Channel")["Sales"].sum()

payment_sales = df.groupby("Payment_Method")["Sales"].sum()

print("\nSales by Category:")
print(category_sales)

print("\nProfit by Region:")
print(region_profit)

print("\nTop 10 Products by Sales:")
print(product_sales.head(10))

print("\nMonthly Sales:")
print(monthly_sales)

print("\nSales by Customer Segment:")
print(segment_sales)

print("\nSales by Channel:")
print(channel_sales)

print("\nSales by Payment Method:")
print(payment_sales)

# ------------------------------------------------------------
# 6. CREATE OUTPUT FOLDERS
# ------------------------------------------------------------

output_folder = Path("outputs")
chart_folder = output_folder / "charts"

chart_folder.mkdir(parents=True, exist_ok=True)

# Save cleaned dataset and summaries
df.to_csv(output_folder / "cleaned_retail_sales.csv", index=False)

category_sales.to_csv(output_folder / "category_sales.csv")
region_profit.to_csv(output_folder / "region_profit.csv")
product_sales.to_csv(output_folder / "product_sales.csv")
monthly_sales.to_csv(output_folder / "monthly_sales.csv")
segment_sales.to_csv(output_folder / "segment_sales.csv")
channel_sales.to_csv(output_folder / "channel_sales.csv")
payment_sales.to_csv(output_folder / "payment_sales.csv")

# ------------------------------------------------------------
# 7. VISUALIZATION USING SUBPLOT (LIKE YOUR SAMPLE)
# ------------------------------------------------------------

plt.figure(figsize=(16, 11))

# Chart 1: Monthly Sales
plt.subplot(2, 2, 1)
plt.plot(monthly_sales.index, monthly_sales.values,
         marker="o", linestyle="dotted")
plt.title("Monthly Sales Trend")
plt.xlabel("Year-Month")
plt.ylabel("Sales")
plt.xticks(rotation=60)
plt.grid()

# Chart 2: Sales by Category
plt.subplot(2, 2, 2)
plt.bar(category_sales.index, category_sales.values)
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.xticks(rotation=30)

# Chart 3: Sales vs Profit
plt.subplot(2, 2, 3)
plt.scatter(df["Sales"], df["Profit"], alpha=0.5)
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.grid()

# Chart 4: Quantity Distribution
plt.subplot(2, 2, 4)
plt.hist(df["Quantity"].dropna(), bins=10, edgecolor="black")
plt.title("Quantity Distribution")
plt.xlabel("Quantity")
plt.ylabel("Number of Records")

plt.tight_layout()
plt.savefig(chart_folder / "sales_analysis_subplot.png", dpi=150)
plt.close()

# ------------------------------------------------------------
# 8. SALES BY REGION
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))
plt.bar(region_profit.index, region_profit.values)
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig(chart_folder / "profit_by_region.png", dpi=150)
plt.show()

# ------------------------------------------------------------
# 9. TOP 10 PRODUCTS
# ------------------------------------------------------------

top_products = product_sales.head(10).sort_values()

plt.figure(figsize=(10, 6))
plt.barh(top_products.index, top_products.values)
plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(chart_folder / "top_10_products.png", dpi=150)
plt.show()

# ------------------------------------------------------------
# 10. SALES BY CUSTOMER SEGMENT
# ------------------------------------------------------------

plt.figure(figsize=(8, 6))
plt.pie(
    segment_sales.values,
    labels=segment_sales.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Sales by Customer Segment")
plt.tight_layout()
plt.savefig(chart_folder / "sales_by_segment.png", dpi=150)
plt.show()

# ------------------------------------------------------------
# 11. SEABORN VISUALIZATION
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=df,
    x="Sales",
    y="Profit",
    hue="Category",
    alpha=0.6
)
plt.title("Sales vs Profit by Category")
plt.tight_layout()
plt.savefig(chart_folder / "seaborn_sales_profit.png", dpi=150)
plt.show()

# ------------------------------------------------------------
# 12. BUSINESS INSIGHTS
# ------------------------------------------------------------

best_category = category_sales.idxmax()
best_region = region_profit.idxmax()
best_product = product_sales.idxmax()
best_channel = channel_sales.idxmax()
best_segment = segment_sales.idxmax()
best_month = monthly_sales.idxmax()

report = f"""
RETAIL SALES ANALYSIS - BUSINESS INSIGHTS
=========================================

Total Orders: {total_orders}
Total Sales: {total_sales:.2f}
Total Cost: {total_cost:.2f}
Total Profit: {total_profit:.2f}
Total Quantity Sold: {total_quantity}
Profit Margin: {profit_margin:.2f}%

Highest Sales Category: {best_category}
Highest Profit Region: {best_region}
Highest Sales Product: {best_product}
Highest Sales Channel: {best_channel}
Highest Sales Customer Segment: {best_segment}
Highest Sales Month: {best_month}

RECOMMENDATIONS
---------------
1. Monitor top-selling products and inventory.
2. Improve performance in low-profit regions.
3. Track monthly sales trends.
4. Compare sales channel performance.
5. Review discounts and profit margins.
"""

print(report)

with open(
    output_folder / "business_insights_report.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(report)

# ------------------------------------------------------------
# 13. PROJECT COMPLETED
# ------------------------------------------------------------

print("\nPROJECT COMPLETED SUCCESSFULLY!")
print("Cleaned dataset and summaries saved in:", output_folder.resolve())
print("Charts saved in:", chart_folder.resolve())

