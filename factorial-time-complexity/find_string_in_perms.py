from itertools import permutations
def find_string_in_perms(text, target):
    # Generate all n! permutations of the characters in text
    for p in permutations(text):
        if "".join(p) == target:
            return True
    return False
# Example usage
text = "abc"
target = "cab"
found = find_string_in_perms(text, target)
print(f"Is '{target}' found in permutations of '{text}'? {found}")
# This function checks if the target string can be formed by any permutation of the text.