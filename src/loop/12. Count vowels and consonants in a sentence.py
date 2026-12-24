from termcolor import colored

text = 'Loops are Fun!'

vowels = 'aeiou'

vowel_count = 0
consonant_count = 0

print(f'{colored("Given text:", (255, 165, 0))} {text}\n')
print(colored('Starting vowel and consonant count...', 'blue'))

for char in text.lower():
    if not char.isalpha():
        continue

    if char in vowels:
        vowel_count += 1

    else:
        consonant_count += 1

print(f'Vowels: {vowel_count}')
print(f'Consonants: {consonant_count}')
