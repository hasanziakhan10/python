text = "Python programming is very interesting"
words=text.split()

longest_words=words[0]

longest_length=len(words[0])

for word in words:
    if len(word)>longest_length:
        longest_words=word
        longest_length=len(word)
print(f"longest word:{longest_words}")
print(f"longest length:{longest_length}")