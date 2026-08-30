matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
]
row=len(matrix)
col=len(matrix[0])

border_sum=0

for i in range(row):
    for j in range(col):
        if i==0 or i==row-1 or j==0 or j==col-1:
            border_sum +=matrix[i][j]
print("The sum of the border elements is:",border_sum)