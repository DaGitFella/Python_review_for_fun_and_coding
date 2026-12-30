def list_comparison_and_boolean_logic(array: list[int]) -> bool:
    """
    This function checks if the given list contains the same first and last numbers.
    It returns True if the first and last numbers are the same, otherwise False.
    """
    if not array:
        return False  # Return False for empty list

    if array[0] == array[-1]:
        return True

    return False


numbers_x = [10, 20, 30, 40, 10]
numbers_y = [75, 65, 35, 75, 30]

print(f'list: {numbers_x} | result is {list_comparison_and_boolean_logic(numbers_x)}')
print(f'list: {numbers_y} | result is {list_comparison_and_boolean_logic(numbers_y)}')
