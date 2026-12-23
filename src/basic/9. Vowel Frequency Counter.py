vowels = 'aeiou'

sentence = 'Learning Python is fun!'

count = len([vowel for vowel in sentence.lower() if vowel in vowels])

print(f'Number of vowels: {count}')
