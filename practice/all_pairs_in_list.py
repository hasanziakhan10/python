numbers = [2, 8, 4, 6, 5, 5]
target = 10


for i in range (len(numbers)):
    for j in range (i+1,len(numbers)):
        if numbers[i]+numbers[j]==target:
            print(f"{numbers[i]}+{numbers[j]}={target}")