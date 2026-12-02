
import numpy as np

# Read input
n = int(input())
numbers = list(map(int, input().split()))

# Create NumPy array
arr = np.array(numbers)

# Display maximum and minimum
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))

# Display elements at indices 1, 3, 5, ...
print("Sliced Array:", arr[1::2])

# Add 5 to every element
result = arr + 5
print("Array after adding 5:", result)

# Display mean with exactly two decimal places
print("Mean: {:.2f}".format(np.mean(arr)))
