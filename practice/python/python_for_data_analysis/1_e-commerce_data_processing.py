# This covers Chapters 2 and 3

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

#####################################################################################
# Additional practice and notes #
## Dictionary lookup and missing values ##

# Consider:
# inventory = {
#     "laptop": 10,
#     "mouse": 0,
#     "keyboard": None
# }

# What does each expression return?
# - `inventory.get("monitor")`
# - `inventory.get("mouse")`
# - `"keyboard" in inventory`
# - `inventory.get("keyboard") is None`

# More importantly, suppose you need to distinguish between:
# 1. A product that doesn't exist in the dictionary.
# 2. A product that exists but has a value of None.
# How would you implement that distinction?

########
# - `inventory.get("monitor")` --> None
# - `inventory.get("mouse")` --> 0
# - `"keyboard" in inventory` --> True
# - `inventory.get("keyboard") is None` --> True

# To distinguish:
# One of:
#   - ("keyboard" in inventory) and (inventory.get("keyboard") is None)
#   - if "keyboard" in inventory and inventory["keyboard"] is None:
#       print("Key exists and its value is None")
#
# Note that option 2 is preferred because it's more explicit and easier to understand (more readable)
#
# Alternative - use sentinel values

# -- Example --

# missing = object()

# value = inventory.get("keyboard", missing)

# if value is missing:
#     print("Key does not exist")
# elif value is None:
#     print("Key exists, but its value is None")
# else:
#     print(f"Value: {value}")

# -- End Example --

# Explanation
# This works because:
#   - `object()` creates a unique object (each has a different reference in memory)
#   - `.get()` returns that objecct only when the key is missing
#   - If the dictionary actually contains `None`, the returned value is `None`, not the sentinel
# This is a useful Python idiom to recognize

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