
import pandas as pd
import matplotlib.pyplot as plt

# 1. Create Dataset
data = {
    "Date": [
        "2026-01-05", "2026-01-10",
        "2026-02-05", "2026-02-12",
        "2026-03-10", "2026-03-15",
        "2026-04-05", "2026-04-12"
    ],
    "Product": [
        "Laptop", "Mobile", "Tablet", "Laptop",
        "Mobile", "Headphones", "Tablet", "Laptop"
    ],
    "Sales": [
        50000, 25000, 15000, 50000,
        25000, 5000, 15000, 50000
    ],
    "City": [
        "Chennai", "Coimbatore", "Salem", "Chennai",
        "Erode", "Salem", "Coimbatore", "Chennai"
    ]
}

df = pd.DataFrame(data)

# 2. Data Cleaning
df["Date"] = pd.to_datetime(df["Date"])
df = df.drop_duplicates()
df = df.dropna()

print("\n========== SALES DATA ANALYSIS ==========")

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

# 3. Sales Summary
print("\n========== SALES SUMMARY ==========")

print("Total Sales:", df["Sales"].sum())
print("Average Sales:", round(df["Sales"].mean(), 2))
print("Total Orders:", len(df))

# 4. Monthly Sales
df["Month"] = df["Date"].dt.strftime("%B")
monthly_sales = df.groupby("Month")["Sales"].sum()

print("\n========== MONTHLY SALES ==========")
print(monthly_sales)

plt.figure(figsize=(9, 5))
monthly_sales.plot(kind="bar")
plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

# 5. Top Selling Products
product_sales = df.groupby("Product")["Sales"].sum()
top_products = product_sales.sort_values(
    ascending=False
).head(5)

print("\n========== TOP SELLING PRODUCTS ==========")
print(top_products)

plt.figure(figsize=(9, 5))
top_products.plot(kind="bar")
plt.title("Top 5 Selling Products")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

# 6. City Wise Sales
city_sales = df.groupby("City")["Sales"].sum()

print("\n========== CITY WISE SALES ==========")
print(city_sales)

plt.figure(figsize=(8, 5))
city_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Sales Distribution By City")
plt.ylabel("")
plt.tight_layout()
plt.show()

# 7. Best Performing City
print("\nBest Performing City:", city_sales.idxmax())

# 8. Save Cleaned Dataset
df.to_csv("cleaned_sales_data.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")
print("\n========== ANALYSIS COMPLETED ==========")
