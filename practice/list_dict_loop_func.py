def analyze_numbers(numbers):

    # Frequency dictionary
    frequency = {}

    for number in numbers:
        if number in frequency:
            frequency[number] += 1
        else:
            frequency[number] = 1

    # Find largest and smallest
    largest = numbers[0]
    smallest = numbers[0]

    for number in numbers:
        if number > largest:
            largest = number

        if number < smallest:
            smallest = number

    # Find second largest
    second_largest = None

    for number in numbers:
        if number != largest:
            if second_largest is None or number > second_largest:
                second_largest = number

    # Find most frequent
    most_frequent = None
    highest_frequency = 0

    for number in frequency:
        if frequency[number] > highest_frequency:
            highest_frequency = frequency[number]
            most_frequent = number

    return largest, smallest, second_largest, frequency, most_frequent


numbers = [4, 2, 7, 2, 9, 4, 2, 8, 9]

largest, smallest, second_largest, frequency, most_frequent = analyze_numbers(numbers)

print("Largest:", largest)
print("Smallest:", smallest)
print("Second largest:", second_largest)

print("\nFrequency:")

for number in frequency:
    print(number, "→", frequency[number])

print("\nMost frequent:", most_frequent)