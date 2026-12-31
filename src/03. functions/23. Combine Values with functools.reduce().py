from functools import reduce

numbers = [2, 3, 4, 5]
words = ['python', 'is', 'wonderfully', 'readable']

product = reduce(lambda x, y: x * y, numbers, 1)
longest_word = reduce(lambda x, y: x if len(x) >= len(y) else y, words)

print(f'Product: {product}')
print(f'Longest word: {longest_word}')
