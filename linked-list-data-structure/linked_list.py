# Step 1: Define the Node class
class Node:
    """An object for storing a single node of a linked list."""
    def __init__(self, data):
        self.data = data
        self.next = None  # The pointer to the next node, initially None

# Step 2: Define the LinkedList class
class LinkedList:
    """An object for managing the linked list."""
    def __init__(self):
        self.head = None  # The list is initially empty

    def append(self, data):
        """Adds a new node with 'data' to the end of the list."""
        new_node = Node(data)
        
        # If the list is empty, the new node becomes the head
        if self.head is None:
            self.head = new_node
            return
            
        # Otherwise, traverse to the end of the list
        last_node = self.head
        while last_node.next:
            last_node = last_node.next
            
        # Set the last node's pointer to the new node
        last_node.next = new_node

    def display(self):
        """Prints the data from each node in the list."""
        elements = []
        current_node = self.head
        while current_node:
            elements.append(current_node.data)
            current_node = current_node.next
        print(" -> ".join(map(str, elements)))

# --- Let's use it ---
my_ll = LinkedList()

my_ll.append(10) # List: 10
my_ll.append(20) # List: 10 -> 20
my_ll.append(30) # List: 10 -> 20 -> 30

print("Linked List contents:")
my_ll.display()
