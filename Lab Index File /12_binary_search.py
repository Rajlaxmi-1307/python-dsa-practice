# Binary Search Program

# Create a sorted list
arr = [10, 20, 30, 40, 50, 60, 70]

# Accept element to search
search = int(input("Enter element to search: "))

# Initialize first and last positions
low = 0
high = len(arr) - 1

# Search element
found = False

while low <= high:

    # Find middle position
    mid = (low + high) // 2

    if arr[mid] == search:
        print("Element found at position:", mid + 1)
        found = True
        break

    elif search < arr[mid]:
        high = mid - 1

    else:
        low = mid + 1

# If element is not found
if found == False:
    print("Element not found")
