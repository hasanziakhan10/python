text = "aabbbccccdd"

freq={}

for char in text:
    if char in freq:
        freq[char] +=1
    else:
        freq[char] = 1

most=0
second=0
most_char=""
second_char=""

for char in freq:
    count=freq[char]

    if count>most:
        second=most
        second_char=most_char

        most=count
        most_char=char

    elif count>second:
        second=count
        second_char=char
print("Most frequent:",most_char," ",most)
print("Second most frequent:",second_char,"",second)