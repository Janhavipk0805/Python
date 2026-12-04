text = "the cat sat on the mat the cat"

words = text.lower().split()
unique_words = set(words)

print("Unique word count:", len(unique_words))