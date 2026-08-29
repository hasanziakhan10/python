
word1 = "hello"
word2 = "hell"

# your logic
freq1={}
freq2={}

for char in word1:
    if char in freq1:
        freq1[char] +=1
    else:
        freq1[char]=1
for char in word2:
    if char in freq2:
        freq2[char] +=1
    else:
        freq2[char]=1

if freq1==freq2:
    print("the words are anagrams")
else:
    print("the words are not anagrams")