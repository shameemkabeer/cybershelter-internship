# Day 17 - Program 3
# Counts how many times each word appears in a sentence

def count_words(sentence):
    counts = {}

    # split the sentence into a list of words
    words = sentence.split()

    for word in words:

        # seen before - add 1 to its count
        if word in counts:
            counts[word] = counts[word] + 1

        # new word - start its count at 1
        else:
            counts[word] = 1

    return counts


print(count_words("the cat sat on the mat the end"))

# edge case - empty sentence
print(count_words(""))

# edge case - only one word
print(count_words("hello"))
