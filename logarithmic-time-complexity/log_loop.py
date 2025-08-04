def logarithmic_loop(n):
    i = n                 # Start with the input value
    while i > 1:          # Keep going as long as i is greater than 1
        i = i // 2        # Halve i using integer division
        print(f"Current i: {i}")  # Show progress
    print("Loop finished")  # Indicate the loop has ended
# Example usage
logarithmic_loop(160)

# OR DO THIS
"""
n = 160
i = n
while i >= 1:
    i = i // 2
    print(f"Current i: {i}")
print("Loop finished")
"""