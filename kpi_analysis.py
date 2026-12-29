
import pandas as pd

df = pd.read_csv("data/olist_orders_dataset.csv")

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    df[column] = pd.to_datetime(df[column], errors="coerce")

total_orders = len(df)

# Order status KPIs
delivered_count = (df["order_status"] == "delivered").sum()
canceled_count = (df["order_status"] == "canceled").sum()

delivered_rate = delivered_count / total_orders * 100
cancellation_rate = canceled_count / total_orders * 100

# Analyze delivered orders with valid delivery dates
delivered = df[
    (df["order_status"] == "delivered")
    & df["order_delivered_customer_date"].notna()
    & df["order_estimated_delivery_date"].notna()
].copy()

# Actual delivery duration
delivered["delivery_duration"] = (
    delivered["order_delivered_customer_date"]
    - delivered["order_purchase_timestamp"]
).dt.total_seconds() / 86400

# Delay relative to estimated date
delivered["delivery_delay"] = (
    delivered["order_delivered_customer_date"]
    - delivered["order_estimated_delivery_date"]
).dt.total_seconds() / 86400

on_time_count = (delivered["delivery_delay"] <= 0).sum()
late_count = (delivered["delivery_delay"] > 0).sum()

valid_delivery_count = len(delivered)

on_time_rate = on_time_count / valid_delivery_count * 100
late_rate = late_count / valid_delivery_count * 100

average_duration = delivered["delivery_duration"].mean()
average_delay = delivered["delivery_delay"].mean()

print("===== FINAL KPI SUMMARY =====")
print(f"Total Orders: {total_orders}")
print(f"Delivered Orders: {delivered_count}")
print(f"Canceled Orders: {canceled_count}")
print(f"Delivered Order Rate: {delivered_rate:.2f}%")
print(f"Cancellation Rate: {cancellation_rate:.2f}%")
print(f"On-Time Delivery Rate: {on_time_rate:.2f}%")
print(f"Late Delivery Rate: {late_rate:.2f}%")
print(f"Average Delivery Duration: {average_duration:.2f} days")
print(f"Average Delivery Delay: {average_delay:.2f} days")
print(f"Valid Delivered Orders for Timing KPIs: {valid_delivery_count}")
