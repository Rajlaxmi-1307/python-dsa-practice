# Linear Search Program

# Create a list
arr = [10, 20, 30, 40, 50]

# Accept element to search
search = int(input("Enter element to search: "))

# Initialize flag
found = False

# Search element
for i in range(len(arr)):

    if arr[i] == search:
        print("Element found at position:", i + 1)
        found = True
        break

# If element is not found
if found == False:
    print("Element not found")
