text = "I love Python programming"

words = text.split()

reversed_words=[]

for i in range(len(words) -1 , -1, -1):
    reversed_words.append(words[i])
print(" ".join(reversed_words))