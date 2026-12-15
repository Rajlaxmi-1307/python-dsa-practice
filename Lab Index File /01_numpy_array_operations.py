import numpy as np

# Create a NumPy array
arr = np.array([10, 20, 30, 40, 50])

print("Original Array:", arr)

# Display array elements
print("Array Elements:", arr)

# Find array dimension
print("Dimensions:", arr.ndim)

# Find array size
print("Array Size:", arr.size)

# Find array shape
print("Array Shape:", arr.shape)

# Find data type
print("Data Type:", arr.dtype)

# Find maximum element
print("Maximum:", np.max(arr))

# Find minimum element
print("Minimum:", np.min(arr))

# Find sum
print("Sum:", np.sum(arr))

# Find average
print("Average:", np.mean(arr))

# Sort array
print("Sorted Array:", np.sort(arr))

# Reverse array
print("Reverse Array:", arr[::-1])
