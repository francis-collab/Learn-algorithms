def find_all_subsets(items):
    if not items:
        return [[]]
    # Recursively find subsets for the rest of the list
    rest_subsets = find_all_subsets(items[1:])
    # Create new subsets by adding the first item
    new_subsets = [subset + [items[0]] for subset in rest_subsets]
    return rest_subsets + new_subsets
# Example usage
original_list = [1, 2, 3, 4, 5, 6, 7]
subsets = find_all_subsets(original_list)
print(f"All subsets of {original_list} are: {subsets}")