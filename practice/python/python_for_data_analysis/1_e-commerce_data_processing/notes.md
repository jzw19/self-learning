This covers Chapters 2 and 3

---

## Dictionary lookup and missing values

Consider:
```python
inventory = {
    "laptop": 10,
    "mouse": 0,
    "keyboard": None
}
```

What does each expression return?
- `inventory.get("monitor")`
- `inventory.get("mouse")`
- `"keyboard" in inventory`
- `inventory.get("keyboard") is None`

More importantly, suppose you need to distinguish between:
1. A product that doesn't exist in the dictionary.
2. A product that exists but has a value of None.

How would you implement that distinction?

- `inventory.get("monitor")` --> None
- `inventory.get("mouse")` --> 0
- `"keyboard" in inventory` --> True
- `inventory.get("keyboard") is None` --> True

To distinguish - one of:
  - ("keyboard" in inventory) and (inventory.get("keyboard") is None)
  - if "keyboard" in inventory and inventory["keyboard"] is None:
      print("Key exists and its value is None")

Note that option 2 is preferred because it's more explicit and easier to understand (more readable)

### Alternative - use sentinel values

Example:
```python
missing = object()

value = inventory.get("keyboard", missing)

if value is missing:
    print("Key does not exist")
elif value is None:
    print("Key exists, but its value is None")
else:
    print(f"Value: {value}")
```

#### Explanation

This works because:
  - `object()` creates a unique object (each has a different reference in memory)
  - `.get()` returns that objecct only when the key is missing
  - If the dictionary actually contains `None`, the returned value is `None`, not the sentinel
This is a useful Python idiom to recognize