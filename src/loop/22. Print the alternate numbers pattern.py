try:
    number_of_iterations = int(input('Type your number: '))
except ValueError:
    print('This value is not a number')
    raise SystemExit(1)

for number in range(1, number_of_iterations + 1, 2):
    print(number, end=' ')
