# This covers Chapter 5

############
# Scenario #
############
# You receive a dataset of e-commerce orders. Your task is to produce a department-level sales report.

import pandas as pd
import numpy as np

orders = pd.DataFrame({
    "order_id": [101, 102, 103, 104, 105, 106, 107, 108],
    "customer": ["Alice", "Bob", "Alice", "Charlie", "Bob", "Alice", "Diana", "Charlie"],
    "product": ["Laptop", "Mouse", "Keyboard", "Laptop", "Monitor", "Mouse", "Keyboard", "Monitor"],
    "department": ["Electronics", "Accessories", "Accessories", "Electronics", "Electronics", "Accessories", "Accessories", "Electronics"],
    "quantity": [1, 2, 1, 1, 2, 3, 2, 1],
    "unit_price": [1000, 25, 75, 1000, 300, 25, 75, 300],
    "discount": [0.10, 0.0, 0.05, 0.0, 0.10, np.nan, 0.0, 0.05]
})

print(f'Original DataFrame:\n{orders}\n')

################
# Requirements #
################
# Implement:
# def analyze_orders(orders: pd.DataFrame) -> pd.DataFrame:
#    ...

# Your function should:
#   1. Avoid modifying the input DataFrame.
#   2. Handle missing discounts by treating them as 0.
#   3. Calculate a revenue column using: [revenue = quantity * unit_price * (1 - discount)]
#   4. Exclude orders with revenue below $100.
#   5. Group the remaining orders by department.
#   6. Calculate the following for each department:
#     - total_orders: number of orders.
#     - total_quantity: sum of quantities.
#     - total_revenue: sum of revenue.
#     - average_order_value: average revenue per order.
#   7. Sort the final result by total_revenue in descending order.
#
# Constraints
#   - Use pandas operations rather than explicit Python loops.
#   - Use vectorized calculations and groupby().
#   - Return a DataFrame.
#   - Make sure the result has a meaningful, clean index.

def analyze_orders(orders: pd.DataFrame) -> pd.DataFrame:
  # 1. Create a deep copy of orders
  cleaned_orders = orders.copy(deep=True)

  # 2. Handle missing discounts by treating them as 0
  cleaned_orders['discount'] = cleaned_orders['discount'].fillna(0)
  print(f'Orders after handling missing discounts:\n{cleaned_orders}\n')

  # 3. Calculate a revenue column using: [revenue = quantity * unit_price * (1 - discount)]
  cleaned_orders['revenue'] = cleaned_orders['quantity'] * cleaned_orders['unit_price'] * (1.0 - cleaned_orders['discount'])
  print(f'Orders with revenue:\n{cleaned_orders}\n')

  # 4. Exclude orders with revenue below $100
  cleaned_orders = cleaned_orders.drop(index=cleaned_orders[cleaned_orders['revenue'] < 100.0].index)
  print(f'Orders after dropping rows with revenue below $100:\n{cleaned_orders}\n')

  # 5. Group the remaining orders by department
  grouped_orders = cleaned_orders.groupby('department')
  print(f'Groups after orders are grouped by department:\n{grouped_orders.groups}\n')

  # 6. Calculations for each department
  # Also reset the index so `department` becomes a regular column again
  aggregated_orders = grouped_orders.agg(
    total_orders=pd.NamedAgg(column='order_id', aggfunc='size'),
    total_quantity=pd.NamedAgg(column='quantity', aggfunc='sum'),
    total_revenue=pd.NamedAgg(column='revenue', aggfunc='sum'),
    average_order_value=pd.NamedAgg(column='revenue', aggfunc='mean')
  ).reset_index()

  # 7. Sort the final result by `total_revenue` in descending order
  sorted_aggregated_orders = aggregated_orders.sort_values(by='total_revenue', ascending=False)
  return sorted_aggregated_orders

# Test happy path
analyzed_orders = analyze_orders(orders)
print(f'analyzed_orders:\n{analyzed_orders}\n')
print(f'analyzed_orders dtypes:\n{analyzed_orders.dtypes}\n')

# Test edge case
print('\n----------------------------------------------------------------------------------------------------------------\n\n')
print('TEST FOR EDGE CASE - Empty Result\n')

empty_result = analyze_orders(
    orders.assign(unit_price=orders['unit_price'] * 0.01)
)

## Expect to print an Empty DataFrame. Data types may differ from those of a nonempty result.
print(f'empty_result:\n{empty_result}\n')
print(f'empty_result dtypes:\n{empty_result.dtypes}\n')
