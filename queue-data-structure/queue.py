# Import the deque object
from collections import deque

# Create a queue
printer_queue = deque()

# Enqueue items (add to the right)
print("Adding 'document1.pdf' to queue")
printer_queue.append('document1.pdf')
print("Adding 'image.png' to queue")
printer_queue.append('image.png')
print("Adding 'report.docx' to queue")
printer_queue.append('report.docx')

print(f"\nCurrent queue: {printer_queue}")

# Dequeue an item (remove from the left)
print("\nProcessing a job...")
processed_job = printer_queue.popleft()
print(f"Processed job: {processed_job}")
print(f"Current queue: {printer_queue}")

# Peek at the front item
print(f"\nNext job in queue: {printer_queue[0]}")
print(f"Current queue: {printer_queue}")
# Check if the queue is empty
if not printer_queue:
    print("\nThe queue is empty.")
else:
    print("\nThe queue is not empty.")
    print(f"Current queue: {printer_queue}")
# Clear the queue
print("\nClearing the queue...")
printer_queue.clear()
print(f"Current queue after clearing: {printer_queue}")

# Example usage
printer_queue = deque(['document1.pdf', 'image.png', 'report.docx'])
print(f"Initial queue: {printer_queue}")
# Check if the queue is empty
if not printer_queue:
    print("The queue is empty.")
else:
    print("The queue is not empty.")
    print(f"Current queue: {printer_queue}")
# Add a new job to the queue
print("Adding 'presentation.pptx' to queue")
printer_queue.append('presentation.pptx')
print(f"Current queue after adding: {printer_queue}")
# Process the next job in the queue
print("Processing the next job...")
processed_job = printer_queue.popleft()
print(f"Processed job: {processed_job}")
print(f"Current queue after processing: {printer_queue}")
# Peek at the next job in the queue
if printer_queue:
    print(f"Next job in queue: {printer_queue[0]}")
else:
    print("The queue is empty, no next job to peek at.")
# Clear the queue
print("Clearing the queue...")
printer_queue.clear()
print(f"Current queue after clearing: {printer_queue}")
# This code demonstrates basic queue operations using a deque from the collections module.
# It includes enqueueing, dequeueing, peeking, checking if empty, and clearing the queue.
# This code demonstrates basic queue operations such as enqueue, dequeue, peek, and clear.
# Queue (FIFO): First one in is the first one out. Use collections.deque with append() and popleft()
# Queue operations are typically O(1) for enqueue and dequeue.
