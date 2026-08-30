numbers = [4, -3, 5, -1, 2, -6, -2, 0, 7]

negatives = []
positives = []

for num in numbers:
    if num < 0:
        negatives.append(num)
    else:
        positives.append(num)

# Combine them back together
result = negatives + positives
print(result)
