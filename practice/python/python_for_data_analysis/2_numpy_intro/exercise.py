############################################
# Practical Exercise - Sales Data Analysis #
############################################

# Implement a function named analyze_sales(prices, quantities) that:
# 1. Accepts two NumPy arrays of equal length.
# 2. Calculates revenue per product using element-wise multiplication.
# 3. Applies a 10% discount to every product's revenue.
# 4. Identifies products with discounted revenue of at least 50.
# 5. Returns:
#    - discounted_revenue: the discounted revenue array.
#    - qualifying_indices: indices of products meeting the threshold.
#    - total_discounted_revenue: the sum of discounted revenue.
#    - average_discounted_revenue: the average discounted revenue.

# Constraints:
# - Use NumPy operations rather than explicit Python loops.
# - Do not modify the input arrays.
# - Use Boolean indexing or np.where() to identify qualifying products.
# - Handle empty input arrays sensibly.

# Test with:
# prices = np.array([10.0, 20.0, 30.0, 40.0])
# quantities = np.array([2, 3, 4, 1])

import numpy as np

def analyze_sales(prices: np.ndarray, quantities: np.ndarray):
  if prices.shape != quantities.shape:
    raise ValueError("prices and quantities must have matching shapes")
  
  # Calculate discounted revenue per product using element-wise multiplication
  discounted_revenue = prices * quantities * 0.9

  # Identify products with discounted revenue of at least 50. Return their indices.
  qualifying_indices = np.where(discounted_revenue >= 50)[0]

  # Calculate aggregate values
  total_discounted_revenue = np.sum(discounted_revenue)
  average_discounted_revenue = (
    np.average(discounted_revenue)
    if discounted_revenue.size > 0
    else None
  )

  return discounted_revenue, qualifying_indices, total_discounted_revenue, average_discounted_revenue

# prices = np.array([10.0, 20.0, 30.0, 40.0])
# quantities = np.array([2, 3, 4, 1])
prices = np.array([])
quantities = np.array([])

discounted_revenue, qualifying_indices, total_discounted_revenue, average_discounted_revenue = analyze_sales(prices, quantities)
print(f'\ndiscounted_revenue: {discounted_revenue}\n\nqualifying_indices: {qualifying_indices}\n\ntotal_discounted_revenue: {total_discounted_revenue}\n\naverage_discounted_revenue: {average_discounted_revenue}\n')