def count_inversions(arr):
    def merge_sort_and_count(sub_arr):
        if len(sub_arr) <= 1:
            return sub_arr, 0

        mid = len(sub_arr) // 2
        left, inv_left = merge_sort_and_count(sub_arr[:mid])
        right, inv_right = merge_sort_and_count(sub_arr[mid:])

        merged, cross_inv = merge_and_count(left, right)
        total_inv = inv_left + inv_right + cross_inv
        return merged, total_inv

    def merge_and_count(left, right):
        merged = []
        i = j = inversions = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                inversions += len(left) - i  # All remaining items in left are inversions
                j += 1

        # Add remaining elements
        merged += left[i:]
        merged += right[j:]

        return merged, inversions

    return merge_sort_and_count(arr)

# Example usage
original_list = [5, 3, 8, 6, 2]
sorted_list, inversions = count_inversions(original_list)
print(f"Sorted list: {sorted_list}, Inversions: {inversions}")
