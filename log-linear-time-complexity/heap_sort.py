import heapq
def heap_sort(arr):
    # Building the heap is O(n)
    heapq.heapify(arr)
    result = []
    # n extractions, each at O(log n)
    while arr:
        result.append(heapq.heappop(arr))
    return result
# Example usage
original_list = [5, 3, 8, 6, 2]
sorted_list = heap_sort(original_list)
print(f"Sorted list: {sorted_list}")