# Define a simple Node class for the Binary Search Tree
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

# Recursive function to search for a value in the BST
def find_in_bst(node, value):
    if node is None or node.value == value:
        return node
    if value < node.value:
        return find_in_bst(node.left, value)
    else:
        return find_in_bst(node.right, value)

# 🔨 Example: Build the tree manually
"""
      10
     /  \
    5    15
   / \
  3   7
"""
root = Node(10)
root.left = Node(5)
root.right = Node(15)
root.left.left = Node(3)
root.left.right = Node(7)

# 🔍 Try finding a value
search_value = 7
found_node = find_in_bst(root, search_value)

# 🖨️ Print result
if found_node:
    print(f"Found value: {found_node.value}")
else:
    print("Value not found")