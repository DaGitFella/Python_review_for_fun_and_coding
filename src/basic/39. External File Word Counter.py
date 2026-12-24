from termcolor import colored

try:
    with open('files/sample.txt', 'r', encoding='utf-8') as file:
        print(f'Reading file {colored("sample.txt", "blue")}...')
        content = file.read()
        words = content.split()

        print(f'The file contains {len(words)} words.')

except FileNotFoundError:
    print(f'File {colored("sample.txt", "red")} not found.')
