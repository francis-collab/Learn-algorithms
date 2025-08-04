def insertion_sort(arr, key):
    for i in range(1, len(arr)):
        current = arr[i]
        j = i - 1
        while j >= 0 and arr[j][key] > current[key]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = current
    return arr

# Sample Data
people = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 30},
    {"name": "Diana", "age": 40},
    {"name": "Eve", "age": 25}
]

# Perform the stable sort
sorted_people = insertion_sort(people.copy(), "age")

# Print results
print("Insertion Sort (Stable):")
for person in sorted_people:
    print(person)
