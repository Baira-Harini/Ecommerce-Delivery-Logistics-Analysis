
import pandas as pd

# Load datasets
orders = pd.read_csv("data/olist_orders_dataset.csv")
order_items = pd.read_csv("data/olist_order_items_dataset.csv")
sellers = pd.read_csv("data/olist_sellers_dataset.csv")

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

# Keep delivered orders with valid delivery dates
delivered_orders = orders[
    (orders["order_status"] == "delivered")
    & orders["order_delivered_customer_date"].notna()
    & orders["order_estimated_delivery_date"].notna()
].copy()

# Calculate delivery duration and delay
delivered_orders["delivery_duration"] = (
    delivered_orders["order_delivered_customer_date"]
    - delivered_orders["order_purchase_timestamp"]
).dt.days

delivered_orders["delivery_delay"] = (
    delivered_orders["order_delivered_customer_date"]
    - delivered_orders["order_estimated_delivery_date"]
).dt.days

delivered_orders["is_late"] = (
    delivered_orders["delivery_delay"] > 0
)

# Merge order items with delivered orders
seller_orders = order_items.merge(
    delivered_orders[
        [
            "order_id",
            "delivery_duration",
            "delivery_delay",
            "is_late"
        ]
    ],
    on="order_id",
    how="inner"
)

# Seller-wise analysis
seller_analysis = seller_orders.groupby("seller_id").agg(
    total_items=("order_id", "count"),
    average_delivery_duration=("delivery_duration", "mean"),
    late_items=("is_late", "sum"),
    average_delivery_delay=("delivery_delay", "mean"),
    total_sales=("price", "sum")
).reset_index()

# Calculate late delivery rate
seller_analysis["late_delivery_rate"] = (
    seller_analysis["late_items"]
    / seller_analysis["total_items"]
    * 100
)

# Merge seller details
seller_analysis = seller_analysis.merge(
    sellers[["seller_id", "seller_state"]],
    on="seller_id",
    how="left"
)

# Filter sellers with at least 50 items
reliable_sellers = seller_analysis[
    seller_analysis["total_items"] >= 50
].copy()

# Sort by late delivery rate
reliable_sellers = reliable_sellers.sort_values(
    by="late_delivery_rate",
    ascending=False
)

# Display top 10
print("\n===== TOP 10 SELLERS BY LATE DELIVERY RATE =====")

print(
    reliable_sellers[
        [
            "seller_id",
            "seller_state",
            "total_items",
            "late_items",
            "late_delivery_rate",
            "average_delivery_duration",
            "total_sales"
        ]
    ].head(10).round(2).to_string(index=False)
)

# Save report
seller_analysis.to_csv(
    "reports/seller_delivery_analysis.csv",
    index=False
)

reliable_sellers.to_csv(
    "reports/sellers_ranked_by_late_rate.csv",
    index=False
)

print("\nSeller analysis completed successfully!")
print("Reports saved in reports folder.")
