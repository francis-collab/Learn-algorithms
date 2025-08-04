def sum_list(arr):
    total = 0
    # Loop runs n times
    for num in arr:
        total += num
    return total
# Example usage
numbers = [1, 2, 3, 4, 5]
result = sum_list(numbers)
print(f"The sum of the list {numbers} is: {result}")
# OR DO THIS
"""
numbers = [1, 2, 3, 4, 5]
total = 0
for num in numbers:
    total += num
print(f"The sum of the list {numbers} is: {total}")
"""