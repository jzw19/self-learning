# Scenario
# You have received a collection of raw e-commerce orders. Your task is to transform them into a customer-level sales summary.

#####################################################################################
# Requirements
# Write a function named summarize_orders(orders) that returns a dictionary keyed by customer name.

# For each customer, calculate:
# - total_orders: number of orders placed.
# - total_items: total number of individual units purchased.
# - total_spent: total amount spent.
# - products: a set of distinct products purchased.

#####################################################################################
# Input data
orders = [
    {"order_id": 101, "customer": "Alice", "items": [
        {"product": "Laptop", "price": 1200, "quantity": 1},
        {"product": "Mouse", "price": 25, "quantity": 2}
    ]},
    {"order_id": 102, "customer": "Bob", "items": [
        {"product": "Keyboard", "price": 75, "quantity": 1}
    ]},
    {"order_id": 103, "customer": "Alice", "items": [
        {"product": "Monitor", "price": 300, "quantity": 2}
    ]},
    {"order_id": 104, "customer": "Charlie", "items": []},
    {"order_id": 105, "customer": "Bob", "items": [
        {"product": "Mouse", "price": 25, "quantity": 3}
    ]}
]

#####################################################################################
# Expected output structure
# {
#     "Alice": {
#         "total_orders": 2,
#         "total_items": 5,
#         "total_spent": 1850,
#         "products": {"Laptop", "Mouse", "Monitor"}
#     },
#     # Bob and Charlie...
# }

#####################################################################################
# Constraints
# 1. Do not modify the input `orders`.
# 2. Use built-in Python data structures and iteration.
# 3. Handle customers with empty order items.
# 4. Do not use Pandas.
# 5. Avoid unnecessary intermediate lists.

#####################################################################################
# import pprint

# def summarize_orders(orders):
#     customer_summary = {}

#     for order in orders:
#         customer = order["customer"]

#         if customer not in customer_summary:
#             customer_summary[customer] = {
#                 "total_orders": 0,
#                 "total_items": 0,
#                 "total_spent": 0,
#                 "products": set()
#             }

#         summary = customer_summary[customer]
#         summary["total_orders"] += 1

#         for item in order["items"]:
#             summary["total_items"] += item["quantity"]
#             summary["total_spent"] += item["price"] * item["quantity"]
#             summary["products"].add(item["product"])

#     return customer_summary

# pp = pprint.PrettyPrinter(indent=2)
# pp.pprint(summarize_orders(orders))


########################################################
## Implementation using defaultdict

import pprint
from collections import defaultdict

def create_customer_summary():
    return {
        "total_orders": 0,
        "total_items": 0,
        "total_spent": 0,
        "products": set()
    }

def summarize_orders(orders):
    orders_by_customer = defaultdict(create_customer_summary)

    for order in orders:
        customer = order["customer"]
        summary = orders_by_customer[customer]

        summary["total_orders"] += 1
        for item in order["items"]:
            summary["total_items"] += item["quantity"]
            summary["total_spent"] += item["price"] * item["quantity"]
            summary["products"].add(item["product"])

    return orders_by_customer

pp = pprint.PrettyPrinter(indent=2)
pp.pprint(summarize_orders(orders))