numbers = [1, 2, 3, 4, 5]
rotated = []
k=2
# 1. Get the last element and place it first
last_item = numbers[len(numbers) - 1]
rotated.append(last_item)

# 2. Use a loop to add the remaining elements (indices 0 to 3)
for i in range(len(numbers) - 1):
    rotated.append(numbers[i])

print(rotated)  # Output: [5, 1, 2, 3, 4]
