numbers = [1, 5, 3, 8, 10, 12, 7]
difference = 2

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):

        if numbers[i] - numbers[j] == difference:
            print(numbers[i], "-", numbers[j], "=", difference)

        elif numbers[j] - numbers[i] == difference:
            print(numbers[i], "-", numbers[j], "=", -difference)