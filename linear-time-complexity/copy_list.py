def copy_list(arr):
    new_arr = []
    # Loop runs n times
    for item in arr:
        new_arr.append(item)
    return new_arr
# Example usage
original_list = [1, 2, 3, 4, 5]
copied_list = copy_list(original_list)
print(f"Copied list: {copied_list}")
# OR DO THIS
"""
original_list = [1, 2, 3, 4, 5]
copied_list = []
for item in original_list:
    copied_list.append(item)
print(f"Copied list: {copied_list}")
"""