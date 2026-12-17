# String Manipulations using Character Array

# Accept string from user
text = input("Enter a string: ")

# Convert string into character array
arr = list(text)

print("Character Array:", arr)

# Find length
print("Length:", len(arr))

# Display each character
print("Characters:")

for ch in arr:
    print(ch)

# Reverse string
print("Reverse:", "".join(arr[::-1]))

# Convert to uppercase
print("Uppercase:", "".join(arr).upper())

# Convert to lowercase
print("Lowercase:", "".join(arr).lower())

# Count vowels
count = 0

for ch in arr:
    if ch.lower() in "aeiou":
        count += 1

print("Vowel Count:", count)
