
import pandas as pd

# Load orders dataset
df = pd.read_csv("data/olist_orders_dataset.csv")

# Timestamp columns
date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

# Convert string columns to datetime
for column in date_columns:
    df[column] = pd.to_datetime(df[column], errors="coerce")

print("DATE CONVERSION COMPLETED!")

print("\nUPDATED DATA TYPES:")
print(df.dtypes)

print("\nMISSING VALUES AFTER CONVERSION:")
print(df[date_columns].isnull().sum())

print("\nDATE RANGE:")
print("First order:", df["order_purchase_timestamp"].min())
print("Last order:", df["order_purchase_timestamp"].max())

print("\nDATASET SHAPE:")
print(df.shape)
