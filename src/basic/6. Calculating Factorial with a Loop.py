def factorial(number: int):
    """
    This function calculates the factorial of a given number.
    It returns the factorial of the number.
    """
    print(f'Calculation factorial of {number}...')

    factorial_x = number

    for i in reversed(range(1, number)):
        factorial_x *= i

    return f'The factorial of {number} is {factorial_x}'


print(factorial(5))
