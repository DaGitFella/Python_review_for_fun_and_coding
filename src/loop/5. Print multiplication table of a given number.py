try:
    number = int(input('Type your number: '))
except ValueError:
    print('Invalid input type for number')
    raise SystemExit(1)

print()
print('Generating multiplication table...')
for factor in range(1, 11):
    product = number * factor
    print(f'{number} x {factor} = {factor}')
