text = "python is easy and python is powerful"

word_list=text.split()


frequency = {}

for word in word_list:
    if word not in frequency:
        frequency[word] = 1
    else:
        frequency[word] += 1

print(frequency)