matrix = [
    [3, 8, 2],
    [10, 4, 6],
    [7, 12, 5]
]

for i in range(len(matrix)):
    # Initialize max with the first element of the current row
    max_in_row = matrix[i][0] 
    
    # Loop through the rest of the elements in this row
    for j in range(len(matrix[i])):
        if matrix[i][j] > max_in_row:
            max_in_row = matrix[i][j]
            
    print(f"Row {i} largest element: {max_in_row}")
