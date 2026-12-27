def reverse_array(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        # Swap the first and last elements
        arr[left], arr[right] = arr[right], arr[left]

        # Move towards the middle
        left = left + 1
        right = right - 1

    return arr


# Test the function with different arrays
array1 = [10, 20, 30, 40, 50]
array2 = [1, 2, 3, 4]
array3 = [100]
array4 = []

print("Original Array 1:", [10, 20, 30, 40, 50])
print("Reversed Array 1:", reverse_array(array1))

print("Reversed Array 2:", reverse_array(array2))
print("Reversed Array 3:", reverse_array(array3))
print("Reversed Array 4:", reverse_array(array4))
