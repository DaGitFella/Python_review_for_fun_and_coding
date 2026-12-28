def factorial(number: int) -> int | str:
    if number < 0:
        return 'Factorial does not exist for negative numbers'

    if number == 0:
        return 1

    factorial = 1

    for n in range(1, number + 1):
        factorial *= n

    return factorial


five_factorial = factorial(5)
print(five_factorial)
