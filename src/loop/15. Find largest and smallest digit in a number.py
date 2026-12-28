from termcolor import colored

try:
    number = int(input('Type your number: '))
except ValueError:
    print('The provided data is not a integer.')
    raise SystemExit(1)

reversed_number: int = 0
digits: list[int] = []


while number > 0:
    digit = number % 10
    digits.append(digit)
    number //= 10

largest_digit = max(digits)
smallest_digit = min(digits)

print(f'Largest digit: {colored(largest_digit, "blue")}')
print(f'Smallest digit: {colored(smallest_digit, "red")}')
