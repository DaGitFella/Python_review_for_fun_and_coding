def check_palindrome_number(number: int) -> bool:
    """
    This function takes a integer as an argument.
    It checks if the number is a palindrome without type conversion.
    It returns a boolean.
    """
    reversed_number = 0
    original_number = number

    while original_number > 0:
        digit = original_number % 10
        reversed_number = reversed_number * 10 + digit
        original_number //= 10

    return reversed_number == number


palindrome_in_range = [
    number for number in range(1, 200) if check_palindrome_number(number)
]

print(palindrome_in_range)
