try:
    number = int(input('Type your number: '))
except ValueError:
    print('The provided data is not a integer.')
    raise SystemExit(1)

reversed_number: int = 0

while number > 0:
    digit = number % 10
    reversed_number = reversed_number * 10 + digit
    number //= 10

print(reversed_number)
