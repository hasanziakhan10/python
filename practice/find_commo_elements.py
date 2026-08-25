list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 60, 70, 10]

common=[]

for num1 in list1:
    for num2 in list2:
        if num1==num2:
            if num1 not in common:
                common.append(num1)
print(common)