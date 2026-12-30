numbers = range(10)

previous: int = 0

print('Printing current and previous number sum in a range(10)')
for number in numbers:
    x_sum = number + previous
    print(f'Current Number {number} Previous Number {previous} Sum: {x_sum}')

    previous = number
