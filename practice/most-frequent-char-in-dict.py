text = "hello"

frequency = {}

for char in text:

    if char not in frequency:
        frequency[char] =1
    else:
        frequency[char] += 1

largest_frequency = 0
most_frequent = ""

for char in frequency:
    if frequency[char] >largest_frequency:
        largest_frequency =  frequency[char]
        most_frequent = char
 
print(largest_frequency)
print(most_frequent)