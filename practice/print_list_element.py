# prints the numbers one by one on next line using temporary  variables
numbers=[10, 25, 7, 40, 18]
for num in numbers:
    print(num)
#=============================================  1    ==================================
# find the total sum and average of the list
numbers=[10,25,7,40,18]
total=0
count=0
for i in numbers:
    total = total + i
    count=count+1
average=total/count
print(total)
print(average)

#=========================             2         ========================

#find the largest number of the list

numbers = [12, 45, 7, 89, 23, 56]

largest=numbers[0]

for i in numbers:
    if i > largest:
            largest=i
print(largest)

#==============================         3         =============================

#find the even and odd numbers in the list in the end tell the total

numbers = [12, 7, 24, 9, 18, 31, 40, 5]
even_count=0
odd_count=0

for i in numbers:
    if (i%2==0):
        even_count=even_count+1
    else:
        odd_count=odd_count+1
print(even_count)
print(odd_count)
#==================================     4             ==================================

#find the number in the list
numbers = [10, 25, 7, 40, 18, 25, 30]
n=int(input("Enter a numbers to found: "))

found=False

for num in numbers:
    if num==n:
        found=True
        break

if found:
    print("the number found")
else:
    print("the number not found")       
#==================================         5         ==================================
#Count Occurrences
numbers = [10, 25, 7, 40, 18, 25, 30, 25, 7]
n=int(input("Enter a numbers: "))
count=0

for num in numbers:
    if n==num:
        count += 1

print(f"{n} appears {count} times")
#==============================  9     ===============================
#Reverse a List

numbers = [10, 20, 30, 40, 50]

reversed_list=[]

for i in range(4,-1,-1):
   reversed_list.append(numbers[i])
    

print(reversed_list)
   
#==================================            6          ==============================
#find the smallest number in the list
numbers = [34, 12, 56, 7, 89, 23]
smallest=numbers[0]

for i in numbers:
    if i < smallest:
            smallest=i
print(smallest)

#============================            7              ===========================

# Count Vowels in a String

n=input("Enter a sentence: ")
vowels="aeiou"
count=0

for char in n:
    if char.lower() in vowels:
        count+=1
print(count)

#===========================                 8         ====================================

#String Palindrome
word = input("Enter a word: ")
reversed_word=""
for char in word:
    reversed_word = char + reversed_word

if word == reversed_word:
    print("the word is a palindorme")
else:
    print("the word is not a palindrome")