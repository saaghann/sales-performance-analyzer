
import pandas as pd
import os

# Load dataset
df = pd.read_csv("data/sales.csv")  
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.to_period("M").astype(str)

# Create reports folder
os.makedirs("reports", exist_ok=True)

# 1. Product-wise report
product_report = df.groupby("Product").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Sales", "sum"),
    Total_Orders=("Order_ID", "nunique")
).reset_index()

product_report = product_report.sort_values(
    by="Total_Revenue", ascending=False
)

product_report.to_csv("reports/product_report.csv", index=False)

# 2. Region-wise report
region_report = df.groupby("Region").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Sales", "sum"),
    Total_Orders=("Order_ID", "nunique")
).reset_index()

region_report = region_report.sort_values(
    by="Total_Revenue", ascending=False
)

region_report.to_csv("reports/region_report.csv", index=False)

# 3. Category-wise report
category_report = df.groupby("Category").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Sales", "sum")
).reset_index()

category_report.to_csv("reports/category_report.csv", index=False)

# 4. Monthly report
monthly_report = df.groupby("Month").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Sales", "sum"),
    Total_Orders=("Order_ID", "nunique")
).reset_index()

monthly_report.to_csv("reports/monthly_report.csv", index=False)

# 5. Overall summary report
summary_report = pd.DataFrame({
    "Metric": [
        "Total Revenue",
        "Total Orders",
        "Total Units Sold",
        "Average Order Value"
    ],
    "Value": [
        df["Sales"].sum(),
        df["Order_ID"].nunique(),
        df["Quantity"].sum(),
        round(df["Sales"].sum() / df["Order_ID"].nunique(), 2)
    ]
})

summary_report.to_csv("reports/overall_summary.csv", index=False)

print("\n========== REPORT EXPORT ==========")
print("Product report exported.")
print("Region report exported.")
print("Category report exported.")
print("Monthly report exported.")
print("Overall summary exported.")

print("\nAll reports saved successfully!")
