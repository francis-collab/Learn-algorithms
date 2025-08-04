def get_permutations(arr):
    if len(arr) == 0: return [[]]
    first = arr[0]
    rest = arr[1:]
    perms_without_first = get_permutations(rest)
    all_perms = []
    # Insert the first element in every possible position
    for p in perms_without_first:
        for i in range(len(p) + 1):
            all_perms.append(p[:i] + [first] + p[i:])
    return all_perms
# Example usage
original_list = [1, 2, 3]
permutations = get_permutations(original_list)
print(f"All permutations of {original_list} are: {permutations}")
