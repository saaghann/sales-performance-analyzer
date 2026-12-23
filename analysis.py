
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/sales.csv")
    
# Convert date 
df["Date"] = pd.to_datetime(df["Date"])
 
# Create month column
df["Month"] = df["Date"].dt.to_period("M")

# =================================
# 1. PRODUCT-WISE REVENUE
# =================================

product_sales = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
product_sales.plot(kind="bar")
plt.title("Product-wise Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("product_revenue.png")
plt.show()

# =================================
# 2. REGION-WISE REVENUE
# =================================

region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar")
plt.title("Region-wise Revenue")
plt.xlabel("Region")
plt.ylabel("Revenue (₹)")
plt.tight_layout()
plt.savefig("region_revenue.png")
plt.show()

# =================================
# 3. MONTHLY SALES TREND
# =================================

monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(12, 6))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()

# =================================
# 4. CATEGORY-WISE SALES
# =================================

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 6))
category_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Category-wise Revenue Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.show()

print("\nAll sales charts generated successfully!")
