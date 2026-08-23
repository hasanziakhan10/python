
a=int(input("enter a number: "))

largest=0
while (a>0):
    digits=a%10
    if digits>largest:
        largest=digits
    a=a//10
    
print("Largest digits: ",largest)

