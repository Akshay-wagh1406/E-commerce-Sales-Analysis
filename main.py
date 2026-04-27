import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("visualizations", exist_ok=True)

try:
    df = pd.read_csv("data/sales_data.csv")

    df["Date"] = pd.to_datetime(df["Date"])

    print("Missing Values:")
    print(df.isnull().sum())

    df["Month"] = df["Date"].dt.month_name()

    # Analysis
    total_sales = df["Total_Sales"].sum()
    best_product = df.groupby("Product")["Total_Sales"].sum().idxmax()

    print("\nTotal Sales:", total_sales)
    print("Best Selling Product:", best_product)

    # Chart 1 Monthly Sales
    monthly_sales = df.groupby("Month")["Total_Sales"].sum()

    monthly_sales.plot(kind="line", marker="o", figsize=(10,5))
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("visualizations/monthly_sales.png")
    plt.show()

    # Chart 2 Product Sales
    product_sales = df.groupby("Product")["Total_Sales"].sum()

    product_sales.plot(kind="bar", figsize=(10,5))
    plt.title("Product Sales")
    plt.xlabel("Product")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig("visualizations/category_sales.png")
    plt.show()

except FileNotFoundError:
    print("File not found.")

except Exception as e:
    print("Unexpected Error:", e)