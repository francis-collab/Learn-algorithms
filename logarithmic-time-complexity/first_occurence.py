def find_first_occurrence(sorted_arr, target):
    low, high = 0, len(sorted_arr) - 1
    result = -1
    while low <= high:
        mid = (low + high) // 2
        if sorted_arr[mid] == target:
            result = mid
            high = mid - 1 # Keep searching on the left
        elif sorted_arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return result
# Example usage
sorted_numbers = [1, 2, 2, 3, 4, 5]
target_to_find = 2
result = find_first_occurrence(sorted_numbers, target_to_find)
if result != -1:
    print(f"The first occurrence of {target_to_find} is at index {result}.")
else:
    print(f"{target_to_find} is not in the list.")