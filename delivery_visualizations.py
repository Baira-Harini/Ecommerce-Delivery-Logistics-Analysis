
import pandas as pd
import matplotlib.pyplot as plt

# Load analysis reports
monthly = pd.read_csv("reports/monthly_delivery_analysis.csv")
states = pd.read_csv("reports/states_ranked_by_late_rate.csv")
sellers = pd.read_csv("reports/sellers_ranked_by_late_rate.csv")

# -------------------------------
# Chart 1: Monthly Late Delivery Rate
# -------------------------------

plt.figure(figsize=(12, 6))

plt.plot(
    monthly["purchase_month"],
    monthly["late_delivery_rate"],
    marker="o"
)

plt.title("Monthly Late Delivery Rate")
plt.xlabel("Month")
plt.ylabel("Late Delivery Rate (%)")
plt.xticks(rotation=90)
plt.grid(True)
plt.tight_layout()

plt.savefig("reports/monthly_late_delivery_rate.png")
plt.show()


# -------------------------------
# Chart 2: Top 10 States by Late Rate
# -------------------------------

top_states = states.head(10)

plt.figure(figsize=(10, 6))

plt.bar(
    top_states["customer_state"],
    top_states["late_delivery_rate"]
)

plt.title("Top 10 States by Late Delivery Rate")
plt.xlabel("State")
plt.ylabel("Late Delivery Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("reports/top_10_states_late_rate.png")
plt.show()


# -------------------------------
# Chart 3: Top 10 Sellers by Late Rate
# -------------------------------

top_sellers = sellers.head(10)

plt.figure(figsize=(12, 6))

plt.bar(
    top_sellers["seller_id"],
    top_sellers["late_delivery_rate"]
)

plt.title("Top 10 Sellers by Late Delivery Rate")
plt.xlabel("Seller ID")
plt.ylabel("Late Delivery Rate (%)")
plt.xticks(rotation=90)
plt.tight_layout()

plt.savefig("reports/top_10_sellers_late_rate.png")
plt.show()


print("\nAll visualizations created successfully!")
print("Charts saved inside reports folder.")
