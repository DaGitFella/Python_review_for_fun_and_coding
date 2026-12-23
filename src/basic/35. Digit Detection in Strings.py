sentence = input('type your sentence: ')

for letter in sentence:
    if letter.isdigit():
        print(f"The string '{sentence}' contains digit: True")
        break

else:
    print(f"The string '{sentence}' contains digit: False")
