def is_even(num):
    # This calculation is a single step
    return num % 2 == 0
# Example usage
num = 9
print(f"{num} is {'even' if is_even(num) else 'odd'}.")

# OR DO THIS
"""
num = 9
if num % 2 == 0:
    print(f"{num} is even.")
else:
    print(f"{num} is odd.")
"""