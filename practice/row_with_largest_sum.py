matrix = [
    [1, 2, 3],
    [10, 2, 1],
    [4, 5, 6],
    [7, 1, 2]
]

largest_sum=0
largest_row=[]

for row in matrix:
    row_sum=0
    for number in row:
        row_sum +=number
    if row_sum > largest_sum:
        largest_sum=row_sum
        largest_row=row

print("row sum:",largest_sum)
print("largest row",largest_row)


