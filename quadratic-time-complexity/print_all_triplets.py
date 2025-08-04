def print_all_triplets(arr):
    for item1 in arr:
        for item2 in arr:
            for item3 in arr:
                print(f"({item1}, {item2}, {item3})")

# Example usage
original_list = [1, 2, 3, 4]
print_all_triplets(original_list)

# TO AVOID REPEATS LIKE (1,1,1) AND PERMUTATIONS LIKE (1,2,3) AND (2,1,3), YOU CAN DO THIS
"""
def print_all_triplets(arr):
    for i in range(len(arr)):
        for j in range(i, len(arr)):
            for k in range(j, len(arr)):
                print(f"({arr[i]}, {arr[j]}, {arr[k]})")
# Example usage
original_list = [1, 2, 3, 4]
print_all_triplets(original_list)
"""