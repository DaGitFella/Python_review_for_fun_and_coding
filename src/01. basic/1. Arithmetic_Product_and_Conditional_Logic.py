arbitrary_check_number = 1000


def multiplication_or_sum(num_1: int, num_2: int) -> int:
    """
    This function checks if the given numbers are such that their product is
    less than or equal to the arbitrary check number.
    It returns the product if true, otherwise returns the sum.
    """
    if num_1 * num_2 <= arbitrary_check_number:
        return num_1 * num_2

    return num_1 + num_2


check_case_1 = multiplication_or_sum(20, 30)
check_case_2 = multiplication_or_sum(40, 30)

print(f'the result is {check_case_1}')
print(f'the result is {check_case_2}')
