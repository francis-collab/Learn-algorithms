def print_all_pairs(arr):
    # Inner loop runs n times for each of the n outer loops
    for item1 in arr:
        for item2 in arr:
            print(f"({item1}, {item2})")
# Example usage
original_list = [1, 2, 3]
print_all_pairs(original_list)
