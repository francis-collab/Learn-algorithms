def remove_duplicates(arr):
    seen = set()
    result = []
    for item in arr:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result
# Example usage
original_list = [1, 2, 2, 3, 4, 4, 5]
unique_list = remove_duplicates(original_list)
print(f"List after removing duplicates: {unique_list}")
# OR DO THIS
"""
original_list = [1, 2, 2, 3, 4, 4, 5]
unique_list = []
seen = set()
for item in original_list:
    if item not in seen:
        seen.add(item)
        unique_list.append(item)
print(f"List after removing duplicates: {unique_list}")
"""