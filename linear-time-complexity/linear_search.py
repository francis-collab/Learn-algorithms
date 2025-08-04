# Pseudo code for linear search algorithm

"""
FUNCTION linear_search(list, target):
  FOR each item IN the list:
    IF the item is equal to the target:
      RETURN "Found it!"
  
  RETURN "Did not find it.
  """

def find_location(search_list, target_value):
  for index, value in enumerate(search_list):
    if value == target_value:
      return index # Returns the position (an integer)
  return None # Returns a special "nothing" value 

search_list = ["John", "Jane", "Doe", "Alice", "Bob", "Charlie", "Eve", "Frank", "Grace"]
target_value = "Peter"
result = find_location(search_list, target_value)
print(f"Target '{target_value}' found at index: {result}" if result is not None else "Target not found in the list.")


