def has_duplicates(arr):
    n = len(arr)
    # Outer loop runs n times
    for i in range(n):
        # Inner loop runs n-i-1 times
        for j in range(i + 1, n):
            if arr[i] == arr[j]:
                return True
    return False
# Example usage
original_list = [1, 2, 3, 4, 5]
duplicates_exist = has_duplicates(original_list)
print(f"Does the list have duplicates? {duplicates_exist}")