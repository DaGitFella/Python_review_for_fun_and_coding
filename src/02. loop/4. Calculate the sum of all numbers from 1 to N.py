from termcolor import colored

try:
    interval = int(input('Enter the interval number (1-n): '))
except ValueError:
    print('Invalid input type for number.')
    raise SystemExit(1)  # or `return` inside a function

print('\nUsing builtin sum method...')
simple_method = sum(range(1, interval + 1))
print(f'The result is {colored(simple_method, "blue")}')

print('\nUsing loop...')
total = 0
for number in range(1, interval + 1):
    total += number

print(f'The result is {colored(total, "blue")}')
