# Create a Sparse Matrix

matrix = [
    [0, 0, 3],
    [0, 0, 0],
    [5, 0, 0]
]

rows = len(matrix)
cols = len(matrix[0])

# Display original matrix
print("Original Matrix:")

for row in matrix:
    print(row)

# Store non-zero elements
print("\nSparse Matrix Representation:")

for i in range(rows):
    for j in range(cols):
        if matrix[i][j] != 0:
            print(i, j, matrix[i][j])
