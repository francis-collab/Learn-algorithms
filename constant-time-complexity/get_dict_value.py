def get_dict_value(my_dict, key):
    # Hash map lookups are O(1) on average
    return my_dict.get(key)
# Example usage
my_dict = {'a': 1, 'b': 2, 'c': 3}
key = 'b'
print(f"The value for key '{key}' is: {get_dict_value(my_dict, key)}")

# OR DO THIS
"""
my_dict = {'a': 1, 'b': 2, 'c': 3}
key = 'b'
if key in my_dict:
    print(f"The value for key '{key}' is: {my_dict[key]}")
else:
    print(f"Key '{key}' not found in the dictionary.")
"""