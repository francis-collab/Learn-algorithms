def selection_sort(arr):
    n = len(arr)
    # Outer loop runs n times
    for i in range(n):
        min_idx = i
        # Inner loop runs n-i times
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
# Example usage
original_list = [5, 3, 8, 6, 2]
sorted_list = selection_sort(original_list)
print(f"Sorted list: {sorted_list}")