n=int(input("enter a number: "))

if(n<0):
    print("the negative numbers are not palindrome")
original=n
reversed_num=0

while n>0:
    digit= n%10
    reversed_num=(reversed_num*10)+digit
    n=n//10

if(original==reversed_num):
    print("the number is palindrome")
else:
    print("the number is not palindrome")
