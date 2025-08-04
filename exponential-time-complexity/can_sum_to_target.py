# Brute-force combination sum: Find all combinations of numbers in a list that sum to a target.

def can_sum_to_target(target, numbers):
    if target == 0: return True
    if target < 0: return False
    # Branch for each number in the list
    for num in numbers:
        if can_sum_to_target(target - num, numbers):
            return True
    return False
# Example usage
target_sum = 7
numbers_list = [1, 2, 3, 4, 5]
result = can_sum_to_target(target_sum, numbers_list)
print(f"Can we sum to {target_sum} using {numbers_list}? {result}")