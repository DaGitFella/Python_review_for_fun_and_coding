import os
import random

from termcolor import colored

options = ['delete', 'keep']

choice = random.choice(options)

with open('files/notes.txt', 'w', encoding='utf-8') as file:
    print(f'Creating file {colored("notes.txt", "blue")}...')
    file.write('Hello, this is my first note.')
    file.write('\nPython file handling is simple.')
    file.write('\nEnd of file.')

if choice == 'delete':
    os.remove('files/notes.txt')

try:
    print('Reading file contents...')
    with open('files/notes.txt', 'r', encoding='utf-8') as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print(f'Could not find {colored("notes.txt", "red")}.')
