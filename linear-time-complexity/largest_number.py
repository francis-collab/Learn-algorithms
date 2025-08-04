# Pseudo code for finding the largest number in a list

"""
FUNCTION findLargestNumber(numbers):
    IF numbers is empty:
        RETURN "List is empty"

    SET largestSoFar = numbers[0]  // Initialize with the first element

    FOR EACH number IN numbers (starting from the second element):
        IF number > largestSoFar:
            SET largestSoFar = number

    RETURN largestSoFar
END FUNCTION
"""

def find_largest_number(numbers):
    """
    This function takes a list of numbers and returns the largest number.
    
    :param numbers: List of numbers
    :return: The largest number in the list
    """
    if not numbers:
        return "The list is empty. No largest number"  # This is edge case handling
    largest_so_far = numbers[0]
    for number in numbers[1:]:
        if number > largest_so_far:
            largest_so_far = number
    return largest_so_far

# Test cases

print(f"Largest in [3, 1, 4, 1, 5, 9, 2, 6]: {find_largest_number([3, 1, 4, 1, 5, 9, 2, 6])}")
print(f"Largest in [10, 5, 20, 8]: {find_largest_number([10, 5, 20, 8])}")
print(f"Largest in [7]: {find_largest_number([7])}")
print(f"Largest in []: {find_largest_number([])}")  