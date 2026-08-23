n = int(input("Enter a number: "))
original = n

# Step 1: Count the total digits using a loop
temp = n
power = 0
while temp > 0:
    power = power + 1
    temp = temp // 10

# Step 2: Calculate the Armstrong sum
total = 0
temp = n  # Reset temp to process digits
while temp > 0:
    digit = temp % 10
    total = total + (digit ** power)
    temp = temp // 10

# Step 3: Final check
if total == original:
    print("This is an Armstrong number")
else:
    print("This is not an Armstrong number")
