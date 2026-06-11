def transpose_matrix(matrix, rows, cols):
    transpose = []

    for j in range(cols):
        row = []
        for i in range(rows):
            row.append(matrix[i][j])
        transpose.append(row)

    return transpose


# Input dimensions
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

# Input matrix
matrix = []
print("Enter matrix elements:")

for i in range(rows):
    row = []
    for j in range(cols):
        element = int(input(f"Element [{i}][{j}]: "))
        row.append(element)
    matrix.append(row)

# Find transpose
transpose = transpose_matrix(matrix, rows, cols)

# Display transpose
print("\nTranspose Matrix:")
for row in transpose:
    print(*row)