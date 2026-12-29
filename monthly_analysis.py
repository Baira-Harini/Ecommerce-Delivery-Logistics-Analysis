
import pandas as pd

# Load orders dataset
orders = pd.read_csv("data/olist_orders_dataset.csv")

# Convert date columns
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"], errors="coerce"
)

orders["order_delivered_customer_date"] = pd.to_datetime(
    orders["order_delivered_customer_date"], errors="coerce"
)

orders["order_estimated_delivery_date"] = pd.to_datetime(
    orders["order_estimated_delivery_date"], errors="coerce"
)

# Filter delivered orders with valid dates
delivered_orders = orders[
    (orders["order_status"] == "delivered")
    & orders["order_purchase_timestamp"].notna()
    & orders["order_delivered_customer_date"].notna()
    & orders["order_estimated_delivery_date"].notna()
].copy()

# Calculate delivery duration
delivered_orders["delivery_duration"] = (
    delivered_orders["order_delivered_customer_date"]
    - delivered_orders["order_purchase_timestamp"]
).dt.days

# Calculate delivery delay
delivered_orders["delivery_delay"] = (
    delivered_orders["order_delivered_customer_date"]
    - delivered_orders["order_estimated_delivery_date"]
).dt.days

# Identify late deliveries
delivered_orders["is_late"] = (
    delivered_orders["delivery_delay"] > 0
)

# Extract purchase month
delivered_orders["purchase_month"] = (
    delivered_orders["order_purchase_timestamp"]
    .dt.to_period("M")
    .astype(str)
)

# Monthly analysis
monthly_analysis = delivered_orders.groupby("purchase_month").agg(
    total_delivered_orders=("order_id", "count"),
    average_delivery_duration=("delivery_duration", "mean"),
    late_orders=("is_late", "sum"),
    average_delivery_delay=("delivery_delay", "mean")
).reset_index()

# Calculate late delivery rate
monthly_analysis["late_delivery_rate"] = (
    monthly_analysis["late_orders"]
    / monthly_analysis["total_delivered_orders"]
    * 100
)

# Sort month-wise
monthly_analysis = monthly_analysis.sort_values(
    by="purchase_month"
)

# Display results
print("\n===== MONTHLY DELIVERY TREND ANALYSIS =====")

print(monthly_analysis.round(2).to_string(index=False))

# Save report
monthly_analysis.to_csv(
    "reports/monthly_delivery_analysis.csv",
    index=False
)

print("\nMonthly analysis completed successfully!")
print("Report saved: reports/monthly_delivery_analysis.csv")
