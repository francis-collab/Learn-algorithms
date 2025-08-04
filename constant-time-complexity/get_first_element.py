def get_first_element(items):
    """
    This function returns the first element of a list.
    
    :param items: List of items
    :return: The first item in the list or None if the list is empty
    """
    if not items:
        return None  # Handle the case where the list is empty
    return items[0]
items = [1, 2, 3, 4, 5]
print(f"The first element of '{items}' is: {get_first_element(items)}")

# OR DO THIS

"""
items = [1, 2, 3, 4, 5]

if items:
    print(f"The first element is: {items[0]}")
else:
    print("List is empty.")
"""