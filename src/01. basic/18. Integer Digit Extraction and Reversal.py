def extract_reversed_integer(number: int):
    """
    This function takes a integer and reverses it without using type conversion.
    It prints the reversed number separated by whitespaces.
    """
    while number > 0:
        print(number % 10, end=' ')
        number //= 10


extract_reversed_integer(7536)
