def captalize_first_letter_from_words(text: str) -> str:
    sliced_text = text.split()

    title_text = []

    for word in sliced_text:
        title_text.append(word.capitalize())

    return ' '.join(title_text)


text = 'hello world from python'
title_text = captalize_first_letter_from_words(text)

print(title_text)
