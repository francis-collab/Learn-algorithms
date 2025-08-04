def timsort_example(arr):
    # Python's built-in sorting is highly optimized
    return sorted(arr)
# Example usage
original_list = [5, 3, 8, 6, 2]
sorted_list = timsort_example(original_list)
print(f"Sorted list: {sorted_list}")
# OR DO THIS
"""
original_list = [5, 3, 8, 6, 2]
def timsort_example(arr):
    return sorted(arr)
sorted_list = timsort_example(original_list)
print(f"Sorted list: {sorted_list}")
"""