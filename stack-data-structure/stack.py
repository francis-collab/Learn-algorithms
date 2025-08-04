# Create a stack
call_stack = []

# Push items onto the stack
print("Pushing 'main()'")
call_stack.append('main()')
print("Pushing 'function_A()'")
call_stack.append('function_A()')
print("Pushing 'function_B()'")
call_stack.append('function_B()')

print(f"\nCurrent stack: {call_stack}")

# Pop an item from the stack
print("\nPopping an item...")
last_function = call_stack.pop()
print(f"Popped item: {last_function}")
print(f"Current stack: {call_stack}")

# Peek at the top item
print(f"\nPeeking at top item: {call_stack[-1]}")
print(f"Current stack: {call_stack}")
# Check if the stack is empty
if not call_stack:
    print("\nThe stack is empty.")
else:
    print("\nThe stack is not empty.")
    print(f"Current stack: {call_stack}")
# Clear the stack
print("\nClearing the stack...")
call_stack.clear()
print(f"Current stack after clearing: {call_stack}")

# Example usage
call_stack = ['main()', 'function_A()', 'function_B()']
print(f"Initial stack: {call_stack}")
# Check if the stack is empty
if not call_stack:
    print("The stack is empty.")
else:
    print("The stack is not empty.")
    print(f"Current stack: {call_stack}")
# Push a new function onto the stack
print("Pushing 'function_C()'")
call_stack.append('function_C()')
print(f"Current stack after pushing: {call_stack}")
# Pop the last function from the stack
print("Popping the last function...")
last_function = call_stack.pop()
print(f"Popped function: {last_function}")
print(f"Current stack after popping: {call_stack}")
# Peek at the top function in the stack
if call_stack:
    print(f"Top function in the stack: {call_stack[-1]}")
else:
    print("The stack is empty, no top function to peek at.")
# Clear the stack
print("Clearing the stack...")
call_stack.clear()
print(f"Current stack after clearing: {call_stack}")
# This code demonstrates basic stack operations such as push, pop, peek, and clear.
# It simulates a call stack where functions are pushed onto the stack when called and popped off
# when they return. The stack is used to keep track of the order of function calls.
# The stack is empty when all functions have returned.
# This is a simple implementation of a stack data structure using a list in Python.
# The stack operations are performed using list methods like append() for push and pop() for pop
# The stack is cleared using the clear() method.
# The stack is used to manage function calls in a Last In First Out (LIFO)
# manner, which is typical in programming languages for managing function calls and returns.
# The stack can be used to track the current state of function calls in a program.
# This code can be extended to include more complex stack operations or to handle specific use cases
# such as error handling or stack overflow conditions.
# This code snippet demonstrates the basic operations of a stack data structure.
