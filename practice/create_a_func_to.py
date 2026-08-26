def analyze_text(text):
    words = text.split()

    # 1. Count words
    word_count=len(words)

    # 2. Count vowels
    vowel_count=0
    vowels="aeiouAEIOU"
    for char in text:
        if char in vowels:
            vowel_count +=1

    # 3. Create frequency dictionary
    frequency={}
    for word in words:
        if word not  in frequency:
            frequency[word]=1
        else:
            frequency[word]+=1



    # 4. Find most frequent word
    largest_frequency=0
    most_word=" "
    for word in frequency:
        if frequency[word]> largest_frequency:
            largest_frequency= frequency[word]
            most_word=word

    return word_count,vowel_count,most_word


text = "python is easy and python is powerful"

words, vowels, most_word = analyze_text(text)

print("Words:", words)
print("Vowels:", vowels)
print("Most frequent word:", most_word)