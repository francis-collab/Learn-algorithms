def add_to_list(items, new_item):
    # Appending is an amortized O(1) operation
    items.append(new_item)
    return items
# Example usage
items = [1, 2, 3]
new_item = 4
print(f"List after adding {new_item}: {add_to_list(items, new_item)}")

# OR DO THIS
"""
items = [1, 2, 3]
new_item = 4
items.append(new_item)
print(f"List after adding {new_item}: {items}")
"""