numbers = [1, 2, 3, 4, 6, 7, 8, 9, 10]

expected = 0
actual = 0

# Calculate expected total
for num1 in range(1,11):
    expected += num1

# Calculate actual total
for num2 in numbers:
    actual +=num2

missing = expected - actual

print("Missing number:", missing)