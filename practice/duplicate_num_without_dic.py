numbers = [4, 2, 7, 2, 9, 4, 2, 8, 9]
duplicates = []

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        # If a match is found and it's not already in our duplicate tracker
        if numbers[i] == numbers[j] and numbers[i] not in duplicates:
            duplicates.append(numbers[i])
            break  # Break inner loop once match found for numbers[i]

print("All duplicate elements:", duplicates)
