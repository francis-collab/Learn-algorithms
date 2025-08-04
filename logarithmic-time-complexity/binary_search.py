"""
FUNCTION binary_search(sorted_list, target):
  SET low = 0
  SET high = last index of the list

  WHILE low is less than or equal to high:
    SET mid = the middle index between low and high

    IF the element at mid is equal to the target:
      RETURN the index mid
    
    ELSE IF the element at mid is less than the target:
      // Target is in the right half
      SET low = mid + 1
      
    ELSE:
      // Target is in the left half
      SET high = mid - 1
      
  // If the loop finishes, the target was not found
  RETURN "Not Found" or None
"""
# A sorted list is required for binary search.
sorted_numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
target_to_find = 23
def binary_search(sorted_list, target_value):
  """
  Finds the index of a target_value in a sorted_list using binary search.
  Returns the index if found, otherwise returns None.
  """
  low = 0
  high = len(sorted_list) - 1 # len() gets the number of items. The last index is always one less.

  # We use a 'while' loop to keep searching as long as our section is valid.
  while low <= high:
    # We use '//' for integer division to make sure 'mid' is not a fraction.
    mid = (low + high) // 2 
    guess = sorted_list[mid] # The value at the middle index

    print(f"Searching section from index {low} to {high}. Middle is index {mid} (value: {guess})...")

    if guess == target_value:
      # Found it!
      return mid
    elif guess < target_value:
      # Our guess was too low, so we search the right half.
      # We move the 'low' pointer past the middle.
      low = mid + 1
    else: # guess > target_value
      # Our guess was too high, so we search the left half.
      # We move the 'high' pointer before the middle.
      high = mid - 1
      
  # If the while loop ends, it means low has crossed high,
  # and the target is not in the list.
  return None

# --- Let's call our function ---
result = binary_search(sorted_numbers, target_to_find)

if result is not None:
  print(f"\nTarget {target_to_find} was found at index {result}.")
else:
  print(f"\nTarget {target_to_find} was not found in the list.")

    