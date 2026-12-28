from termcolor import colored

try:
    number = int(input('Type your number: '))
except ValueError:
    print('The provided data is not a integer.')
    raise SystemExit(1)

original_number = number
reversed_number: int = 0

while number > 0:
    digit = number % 10
    reversed_number = reversed_number * 10 + digit
    number //= 10

if reversed_number == original_number:
    print(
        f'The number {colored(original_number, "blue")} is a \
{colored("palindrome", "green")}'
    )

else:
    print(
        f'The number {colored(original_number, "blue")} is not a \
{colored("palindrome", "red")}'
    )
