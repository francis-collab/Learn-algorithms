# Pseudo code for finding the smallest number in a list

"""
FUNCTION findSmallestNumber(numbers):
    IF numbers is empty:
        RETURN "List is empty"

    SET smallestSoFar = numbers[0]  // Initialize with the first element

    FOR EACH number IN numbers (starting from the second element):
        IF number < smallestSoFar:
            SET smallestSoFar = number

    RETURN smallestSoFar
END FUNCTION
"""

def find_smallest_number(numbers):
    """
    This function takes a list of numbers and returns the smallest number.
    
    :param numbers: List of numbers
    :return: Smallest number in the list
    """
    if not numbers:
        return "List is empty"
    smallest_so_far = numbers[0]
    for number in numbers[1:]:
       if number < smallest_so_far:
            smallest_so_far = number
    return smallest_so_far           

# Test cases

print(f"Smallest in [3, 1, 4, 1, 5, 9, 2, 6]: {find_smallest_number([3, 1, 4, 1, 5, 9, 2, 6])}")
print(f"Smallest in [10, 5, 20, 8]: {find_smallest_number([10, 5, 20, 8])}")
print(f"Smallest in [7]: {find_smallest_number([7])}")
print(f"Smallest in []: {find_smallest_number([])}")  