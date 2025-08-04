def merge_sort(arr): # Simplified stub
    # The core idea is the recursive split and merge
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    # The merging process (not fully shown) is O(n)
    return left + right # Simplified merge
# Example usage
original_list = [5, 3, 8, 6, 2]
sorted_list = merge_sort(original_list)
print(f"Sorted list: {sorted_list}")
# OR DO THIS
"""
original_list = [5, 3, 8, 6, 2]
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return left + right
sorted_list = merge_sort(original_list)
print(f"Sorted list: {sorted_list}")
"""