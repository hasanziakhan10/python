numbers = [0, 5, 0, 3, 8, 0, 2, 7]

result = []
zero_count=0

for num in numbers:
    if num !=0:
        result.append(num)
    else:
        zero_count +=1

# What should happen to the zeros?
for i in range(zero_count):
    result.append(0)
print(result)