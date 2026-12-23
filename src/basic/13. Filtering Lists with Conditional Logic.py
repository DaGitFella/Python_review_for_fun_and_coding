def check_if_divisible(num_array: list[int], divisor: int) -> str:
    """
    This function checks which numbers in the given list
    are divisible by the specified divisor.
    It returns a list of numbers that are divisible by the divisor.
    """
    divisible_numbers = [num for num in num_array if num % divisor == 0]
    return f'Divisible by {divisor}:\n {", ".join(map(str, divisible_numbers))}'


num_list = [10, 20, 33, 46, 55]
print(check_if_divisible(num_list, 11))
