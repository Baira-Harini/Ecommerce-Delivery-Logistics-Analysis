
import pandas as pd

df = pd.read_csv("data/olist_orders_dataset.csv")

print("MISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

print("\nDUPLICATE ORDER IDs:")
print(df["order_id"].duplicated().sum())

print("\nDATA TYPES:")
print(df.dtypes)

print("\nORDER STATUS:")
print(df["order_status"].value_counts())

print("\nDATASET INFO:")
df.info()
