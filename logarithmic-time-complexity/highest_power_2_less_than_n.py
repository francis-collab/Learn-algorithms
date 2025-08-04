def highest_power_of_2(n):
    power = 1
    # Loop continues until power * 2 exceeds n
    while power * 2 <= n:
        power *= 2
    return power
# Example usage
n = 33
print(f"The highest power of 2 less than or equal to {n} is: {highest_power_of_2(n)}")
# OR DO THIS
"""
n = 33
power = 1
while power * 2 <= n:
    power *= 2
print(f"The highest power of 2 less than or equal to {n} is: {power}")
"""