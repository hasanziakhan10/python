
reversed_num= 0
a=int(input("Enter a number: "))
while a>0:
    digit= a % 10   
    reversed_num= (reversed_num * 10)+ digit
    a= a//10
print("Reversed Number: ",reversed_num)
