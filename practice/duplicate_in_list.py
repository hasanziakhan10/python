numbers = [10, 20, 30, 20, 40, 10, 50]

duplicates=[]

for num in numbers:
    count=0

    for x in numbers:
        if x==num:
            count +=1
    if count >1 and num not in duplicates:
        duplicates.append(num)
print(duplicates)


