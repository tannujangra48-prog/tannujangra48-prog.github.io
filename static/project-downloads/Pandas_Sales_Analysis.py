<<<<<<< HEAD
"""Sales summary using pandas. Install with: python -m pip install pandas."""

import pandas as pd


sales = pd.DataFrame(
    [
        {"date": "2026-01-03", "region": "North", "product": "Laptop", "units": 2, "price": 55000},
        {"date": "2026-01-05", "region": "South", "product": "Mouse", "units": 5, "price": 700},
        {"date": "2026-01-08", "region": "North", "product": "Keyboard", "units": 3, "price": 1800},
        {"date": "2026-01-12", "region": "West", "product": "Laptop", "units": 1, "price": 55000},
        {"date": "2026-01-16", "region": "South", "product": "Monitor", "units": 2, "price": 12000},
        {"date": "2026-01-19", "region": "West", "product": "Mouse", "units": 8, "price": 700},
    ]
)

sales["date"] = pd.to_datetime(sales["date"], errors="coerce")
sales["revenue"] = sales["units"] * sales["price"]
sales = sales.dropna(subset=["date", "region", "product"])

print("Sales by region")
print(sales.groupby("region", as_index=False)["revenue"].sum())
print("\nSales by product")
print(sales.groupby("product", as_index=False)["revenue"].sum())
print(f"\nTotal revenue: Rs. {sales['revenue'].sum():,.2f}")
=======
"""Sales summary using pandas. Install with: python -m pip install pandas."""

import pandas as pd


sales = pd.DataFrame(
    [
        {"date": "2026-01-03", "region": "North", "product": "Laptop", "units": 2, "price": 55000},
        {"date": "2026-01-05", "region": "South", "product": "Mouse", "units": 5, "price": 700},
        {"date": "2026-01-08", "region": "North", "product": "Keyboard", "units": 3, "price": 1800},
        {"date": "2026-01-12", "region": "West", "product": "Laptop", "units": 1, "price": 55000},
        {"date": "2026-01-16", "region": "South", "product": "Monitor", "units": 2, "price": 12000},
        {"date": "2026-01-19", "region": "West", "product": "Mouse", "units": 8, "price": 700},
    ]
)

sales["date"] = pd.to_datetime(sales["date"], errors="coerce")
sales["revenue"] = sales["units"] * sales["price"]
sales = sales.dropna(subset=["date", "region", "product"])

print("Sales by region")
print(sales.groupby("region", as_index=False)["revenue"].sum())
print("\nSales by product")
print(sales.groupby("product", as_index=False)["revenue"].sum())
print(f"\nTotal revenue: Rs. {sales['revenue'].sum():,.2f}")
>>>>>>> origin/main
