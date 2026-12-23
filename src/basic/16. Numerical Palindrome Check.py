def check_for_palindrome(number: int):
    """
    This function takes a number and checks if it's a palindrome number.
    It returns the a positive message if true, otherwise a negative one.
    """
    original_to_string = str(number)
    reversed_number = original_to_string[::-1]

    if original_to_string == reversed_number:
        return f'Number {number} is palindrome number'

    return f'Number {number} is not palindrome number'


print(check_for_palindrome(125))
print(check_for_palindrome(121))
