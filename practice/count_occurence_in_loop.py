matrix = [
    [1, 2, 3],
    [2, 5, 2],
    [7, 2, 9]
]

target = 2

count=0

for row in matrix:  # Outer loop for rows
  for item in row:  # Inner loop for columns
    if item==target:
        count+=1
    
print(count)  