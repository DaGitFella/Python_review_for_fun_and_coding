def recursive_factorial(number: int) -> int | str:

    if number < 0:
        return 'Factorial not defined for negative numbers'

    if number in {0, 1}:
        return 1

    return number * recursive_factorial(number - 1)


number = 5

result = recursive_factorial(number)
print(f'The factorial of {number} is {result}')
