<<<<<<< HEAD
"""Descriptive statistics with NumPy. Install with: python -m pip install numpy."""

import numpy as np


daily_sales = np.array([1250, 980, 1420, 1110, 1675, 1340, 1530], dtype=float)

print(f"Days recorded: {daily_sales.size}")
print(f"Total sales: Rs. {np.sum(daily_sales):,.2f}")
print(f"Average daily sales: Rs. {np.mean(daily_sales):,.2f}")
print(f"Median daily sales: Rs. {np.median(daily_sales):,.2f}")
print(f"Lowest day: Rs. {np.min(daily_sales):,.2f}")
print(f"Highest day: Rs. {np.max(daily_sales):,.2f}")
print(f"Standard deviation: Rs. {np.std(daily_sales):,.2f}")
=======
"""Descriptive statistics with NumPy. Install with: python -m pip install numpy."""

import numpy as np


daily_sales = np.array([1250, 980, 1420, 1110, 1675, 1340, 1530], dtype=float)

print(f"Days recorded: {daily_sales.size}")
print(f"Total sales: Rs. {np.sum(daily_sales):,.2f}")
print(f"Average daily sales: Rs. {np.mean(daily_sales):,.2f}")
print(f"Median daily sales: Rs. {np.median(daily_sales):,.2f}")
print(f"Lowest day: Rs. {np.min(daily_sales):,.2f}")
print(f"Highest day: Rs. {np.max(daily_sales):,.2f}")
print(f"Standard deviation: Rs. {np.std(daily_sales):,.2f}")
>>>>>>> origin/main
