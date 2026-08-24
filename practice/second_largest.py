n1 = int(input("enter the first number: "))
n2 = int(input("enter the second number: "))
n3 = int(input("enter the third number: "))
n4 = int(input("enter the fourth number: "))
n5 = int(input("enter the fifth number: "))

# Step 1: Compare the first two numbers to set up your baseline
if n1 > n2:
    largest = n1
    second_largest = n2
else:
    largest = n2
    second_largest = n1

# Step 2: Compare n3 against your baseline
if n3 > largest:
    second_largest = largest
    largest = n3
elif n3 > second_largest:
    second_largest = n3

# Step 3: Compare n4
if n4 > largest:
    second_largest = largest
    largest = n4
elif n4 > second_largest:
    second_largest = n4

# Step 4: Compare n5
if n5 > largest:
    second_largest = largest
    largest = n5
elif n5 > second_largest:
    second_largest = n5

# Print the final results
print("largest is ", largest)
print("second largest is ", second_largest)
    