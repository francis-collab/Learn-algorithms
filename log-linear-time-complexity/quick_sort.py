def quick_sort(arr): # Simplified stub
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    # Partitioning is O(n), recursion depth is O(log n)
    return quick_sort(left) + middle + quick_sort(right)
# Example usage
original_list = [5, 3, 8, 6, 2]
sorted_list = quick_sort(original_list)
print(f"Sorted list: {sorted_list}")
# OR DO THIS
"""
original_list = [5, 3, 8, 6, 2]
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)
sorted_list = quick_sort(original_list)
print(f"Sorted list: {sorted_list}")
"""