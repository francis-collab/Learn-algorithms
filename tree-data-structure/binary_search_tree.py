# collections.deque is needed for the BFS traversal
from collections import deque

class Node:
    """An object for storing a single node of a binary search tree."""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BinarySearchTree:
    """A class for a Binary Search Tree."""
    def __init__(self):
        self.root = None

    ## Core Operations ##

    def insert(self, key):
        """Inserts a new key into the BST."""
        if self.root is None:
            self.root = Node(key)
        else:
            self._insert_recursive(self.root, key)

    def _insert_recursive(self, current_node, key):
        """A private helper method for recursive insertion."""
        if key < current_node.key:
            if current_node.left is None:
                current_node.left = Node(key)
            else:
                self._insert_recursive(current_node.left, key)
        elif key > current_node.key:
            if current_node.right is None:
                current_node.right = Node(key)
            else:
                self._insert_recursive(current_node.right, key)

    def search(self, key):
        """Searches for a key in the BST."""
        return self._search_recursive(self.root, key)

    def _search_recursive(self, current_node, key):
        """A private helper method for recursive searching."""
        if current_node is None or current_node.key == key:
            return current_node is not None
        if key < current_node.key:
            return self._search_recursive(current_node.left, key)
        else:
            return self._search_recursive(current_node.right, key)

    ## Depth-First Search (DFS) Traversal Methods ##

    def inorder_traversal(self):
        """Returns a list of keys from an in-order traversal (Left, Node, Right)."""
        elements = []
        self._inorder_recursive(self.root, elements)
        return elements

    def _inorder_recursive(self, node, elements):
        if node:
            self._inorder_recursive(node.left, elements)
            elements.append(node.key)
            self._inorder_recursive(node.right, elements)

    def preorder_traversal(self):
        """Returns a list of keys from a pre-order traversal (Node, Left, Right)."""
        elements = []
        self._preorder_recursive(self.root, elements)
        return elements

    def _preorder_recursive(self, node, elements):
        if node:
            elements.append(node.key)
            self._preorder_recursive(node.left, elements)
            self._preorder_recursive(node.right, elements)

    def postorder_traversal(self):
        """Returns a list of keys from a post-order traversal (Left, Right, Node)."""
        elements = []
        self._postorder_recursive(self.root, elements)
        return elements

    def _postorder_recursive(self, node, elements):
        if node:
            self._postorder_recursive(node.left, elements)
            self._postorder_recursive(node.right, elements)
            elements.append(node.key)

    ## Breadth-First Search (BFS) Traversal Method ##

    def bfs_traversal(self):
        """Returns a list of keys from a breadth-first (level-order) traversal."""
        if self.root is None:
            return []
        elements = []
        queue = deque([self.root])
        while queue:
            current_node = queue.popleft()
            elements.append(current_node.key)
            if current_node.left:
                queue.append(current_node.left)
            if current_node.right:
                queue.append(current_node.right)
        return elements

# --- Example Usage ---
bst = BinarySearchTree()
nodes_to_insert = [50, 30, 70, 20, 40, 60, 80]
for key in nodes_to_insert:
    bst.insert(key)

print(f"Is 40 in the tree? {bst.search(40)}")
print(f"Is 99 in the tree? {bst.search(99)}")
print("-" * 20)
print("Traversal Outputs:")
print(f"In-Order:   {bst.inorder_traversal()}")
print(f"Pre-Order:  {bst.preorder_traversal()}")
print(f"Post-Order: {bst.postorder_traversal()}")
print(f"BFS:        {bst.bfs_traversal()}")
# This code defines a Binary Search Tree (BST) with methods for insertion, searching, and various traversal techniques.
# The BST allows for efficient searching and sorting of data, with O(log n) complexity for
# balanced trees. The traversal methods include in-order, pre-order, post-order, and breadth-first search (BFS).
# The example usage demonstrates how to create a BST, insert nodes, search for keys, and perform traversals.
