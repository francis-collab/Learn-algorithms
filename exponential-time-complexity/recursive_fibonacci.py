def recursive_fibonacci(n):
    if n <= 1:
        return n
    # Each call branches into two more
    return recursive_fibonacci(n-1) + recursive_fibonacci(n-2)
# Example usage
n = 5
result = recursive_fibonacci(n)
print(f"The {n}th Fibonacci number is: {result}")
