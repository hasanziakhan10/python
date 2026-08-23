# def factorial(n):
#     if(n==0 or n==1):
#         return 1
#     return n * factorial(n-1)

# n=int(input("Enter a number: "))
# print(f"the factorial of this number is : {factorial(n)}")


n=int(input("Enter a number: "))
total=1
if(n==0 or n==1):
    print("the factorial is 1")
else:
    for i in range (1,n+1):
        total = total*i

print("the factorial is: ",total)