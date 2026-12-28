text = 'apple banana apple orange banana apple'

words = text.split()

single_words = sorted(set(text.split()))

word_count = {}

for word in single_words:
    frequency = words.count(word)

    word_count[word] = frequency

print(word_count)
