def bubble_sort(arr):
    n = len(arr)
    # Outer loop: go through the array n times
    for i in range(n):
        # Inner loop: compares each pair of adjacent elements
        for j in range(0, n-i-1):
            # If elements are in the wrong order, swap them
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
# Example usage
original_list = [5, 3, 8, 6, 2]
sorted_list = bubble_sort(original_list)
print(f"Sorted list: {sorted_list}")
