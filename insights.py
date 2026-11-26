
import pandas as pd

# Load dataset
df = pd.read_csv("data/sales.csv")

df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.to_period("M")

# Calculate business metrics
total_revenue = df["Sales"].sum()
total_orders = df["Order_ID"].nunique()
total_quantity = df["Quantity"].sum()
average_order_value = total_revenue / total_orders

# Product analysis
product_sales = df.groupby("Product")["Sales"].sum()
best_product = product_sales.idxmax()
worst_product = product_sales.idxmin()

# Region analysis
region_sales = df.groupby("Region")["Sales"].sum()
best_region = region_sales.idxmax()
worst_region = region_sales.idxmin()

# Category analysis
category_sales = df.groupby("Category")["Sales"].sum()
best_category = category_sales.idxmax()

# Monthly analysis
monthly_sales = df.groupby("Month")["Sales"].sum()
best_month = monthly_sales.idxmax()
worst_month = monthly_sales.idxmin()

# Revenue contribution
best_category_percentage = (
    category_sales[best_category] / total_revenue
) * 100

print("\n====================================")
print("       SALES BUSINESS INSIGHTS")
print("====================================")

print("\n1. OVERALL PERFORMANCE")
print("Total Revenue: ₹", round(total_revenue, 2))
print("Total Orders:", total_orders)
print("Total Units Sold:", total_quantity)
print("Average Order Value: ₹", round(average_order_value, 2))

print("\n2. PRODUCT INSIGHTS")
print("Top Revenue Product:", best_product)
print("Lowest Revenue Product:", worst_product)

print("\n3. REGIONAL INSIGHTS")
print("Best Region:", best_region)
print("Lowest Performing Region:", worst_region)

print("\n4. CATEGORY INSIGHTS")
print("Best Category:", best_category)
print(
    "Revenue Contribution:",
    round(best_category_percentage, 2), "%"
)

print("\n5. MONTHLY INSIGHTS")
print("Best Sales Month:", best_month)
print("Lowest Sales Month:", worst_month)

print("\n====================================")
print("       BUSINESS RECOMMENDATIONS")
print("====================================")

print(
    f"1. Focus marketing efforts on {best_product}, "
    "the highest-revenue product."
)

print(
    f"2. Investigate opportunities to improve sales "
    f"in the {worst_region} region."
)

print(
    f"3. Strengthen the {best_category} category, "
    "which contributes the most revenue."
)

print(
    f"4. Study the factors behind strong sales in {best_month}."
)

print(
    f"5. Investigate the reasons for lower sales in {worst_month}."
)

print("\nBusiness insights generated successfully!")
