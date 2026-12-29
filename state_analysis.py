
import pandas as pd

# Load datasets
orders = pd.read_csv("data/olist_orders_dataset.csv")
customers = pd.read_csv("data/olist_customers_dataset.csv")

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

# Merge orders and customers
merged_data = orders.merge(
    customers[["customer_id", "customer_state"]],
    on="customer_id",
    how="left"
)

# Consider only delivered orders with valid dates
delivered_data = merged_data[
    (merged_data["order_status"] == "delivered")
    & merged_data["order_delivered_customer_date"].notna()
    & merged_data["order_estimated_delivery_date"].notna()
    & merged_data["order_purchase_timestamp"].notna()
].copy()

# Calculate delivery duration and delay
delivered_data["delivery_duration"] = (
    delivered_data["order_delivered_customer_date"]
    - delivered_data["order_purchase_timestamp"]
).dt.days

delivered_data["delivery_delay"] = (
    delivered_data["order_delivered_customer_date"]
    - delivered_data["order_estimated_delivery_date"]
).dt.days

# Identify late deliveries
delivered_data["is_late"] = (
    delivered_data["delivery_delay"] > 0
)

# State-wise analysis
state_analysis = delivered_data.groupby("customer_state").agg(
    total_delivered_orders=("order_id", "count"),
    late_orders=("is_late", "sum"),
    average_delivery_duration=("delivery_duration", "mean"),
    average_delivery_delay=("delivery_delay", "mean")
).reset_index()

# Calculate late delivery rate
state_analysis["late_delivery_rate"] = (
    state_analysis["late_orders"]
    / state_analysis["total_delivered_orders"]
    * 100
)

# Sort by delivered orders
state_analysis = state_analysis.sort_values(
    by="total_delivered_orders",
    ascending=False
)

print("\n===== STATE-WISE DELIVERY ANALYSIS =====")

print(
    state_analysis.head(10)[
        [
            "customer_state",
            "total_delivered_orders",
            "late_orders",
            "late_delivery_rate",
            "average_delivery_duration",
            "average_delivery_delay"
        ]
    ].round(2)
)

# Save state-wise analysis
state_analysis.to_csv(
    "reports/state_wise_delivery_analysis.csv",
    index=False
)

# Consider states with at least 500 delivered orders
reliable_states = state_analysis[
    state_analysis["total_delivered_orders"] >= 500
].copy()

# Sort by late delivery rate
reliable_states = reliable_states.sort_values(
    by="late_delivery_rate",
    ascending=False
)

print("\n===== TOP 10 STATES BY LATE DELIVERY RATE =====")

print(
    reliable_states[
        [
            "customer_state",
            "total_delivered_orders",
            "late_orders",
            "late_delivery_rate",
            "average_delivery_duration"
        ]
    ].head(10).round(2)
)

# Save ranked results
reliable_states.to_csv(
    "reports/states_ranked_by_late_rate.csv",
    index=False
)

print("\nAnalysis completed successfully!")
print("CSV files saved inside reports folder.")
