numbers = [45, 12, 78, 3, 56, 21]

smallest=numbers[0]
second_smallest=numbers[0]

for num in numbers:
    if num<smallest:
        second_smallest=smallest
        smallest=num
    elif num<second_smallest and num !=smallest:
        second_smallest=num
print(second_smallest)
print(smallest)
    