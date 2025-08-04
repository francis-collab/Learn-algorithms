def bubble_sort(arr, key):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j][key] > arr[j+1][key]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

# Sample Data
people = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 30},
    {"name": "Diana", "age": 40},
    {"name": "Eve", "age": 25}
]

# Perform bubble sort
sorted_people = bubble_sort(people.copy(), "age")

# Print results
print("Bubble Sort (Stable):")
for person in sorted_people:
    print(person)
