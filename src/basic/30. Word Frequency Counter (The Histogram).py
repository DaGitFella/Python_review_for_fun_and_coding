def count_words_in_sentence(sentence: str) -> dict:
    words = sentence.lower().split()

    single_words = sorted(set(words))

    frequency = {}

    for word in single_words:
        frequency[word] = words.count(word)

    return frequency


text = 'cat Cat cake Cake'

word_count = count_words_in_sentence(text)

print(word_count)
