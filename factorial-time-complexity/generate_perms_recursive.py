def generate_perms_recursive(arr, k=0):
    if k == len(arr):
        print(arr) # Base case: a permutation is found
    else:
        # For each position k, swap with every element after it
        for i in range(k, len(arr)):
            arr[k], arr[i] = arr[i], arr[k]
            generate_perms_recursive(arr, k + 1)
            arr[k], arr[i] = arr[i], arr[k] # Backtrack
# Example usage
original_list = [1, 2, 3]
generate_perms_recursive(original_list)
print(f"All permutations of {original_list} are generated recursively.")
