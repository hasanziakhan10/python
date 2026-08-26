text = "aabbcde"

frequency = {}

for char in text:
    if char not in frequency:
        frequency[char]=1
    else:
        frequency[char]+=1
first_non_repeatig=None

for char in text:
    if frequency[char]==1:
        first_non_repeatig=char
        break
if first_non_repeatig:
    print("first non repeating character is: ",first_non_repeatig)
else:
    print("All characters are repeating ")