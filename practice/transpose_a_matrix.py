matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

row=len(matrix)
cols=len(matrix[0])

transposed=[]
for i in range(cols):
    blank_row=[]
    for j in range(row):
        blank_row.append(0)
    transposed.append(blank_row)
for i in range(row):
    for j in range(cols):
        transposed[j][i]=matrix[i][j]
print("Transposed Matrix:")
for row in transposed:
    print(row)


