def generate_downward_half_pyramid_pattern(rows: int) -> None:
    """
    This function takes the number of rows as an integer.
    It prints a downward half pyramid pattern.
    """
    for i in reversed(range(rows + 1)):
        print('*' * i)


generate_downward_half_pyramid_pattern(6)
