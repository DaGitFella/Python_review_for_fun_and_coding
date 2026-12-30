try:
    number = int(input('Type your number: '))
except ValueError:
    print('The provided data is not a integer.')
    raise SystemExit(1)

digits = 0

while number > 0:
    digits += 1
    number //= 10

print(digits)
