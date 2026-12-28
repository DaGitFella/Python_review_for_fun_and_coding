from math import pow


def digit_count(number: int) -> int:
    count = 0

    while number > 0:
        count += 1
        number //= 10

    return count


def digit_extraction(number: int) -> list[int]:
    digits: list[int] = []

    while number > 0:
        digit = number % 10
        digits.append(digit)
        number //= 10

    return digits


def check_armstrong_number(number: int) -> bool | str:

    number_of_digits = digit_count(number)
    digits = digit_extraction(number)

    pows = map(lambda x: pow(x, number_of_digits), digits)

    result = sum(pows)

    return result == number


print('Yes' if check_armstrong_number(153) else 'no')
