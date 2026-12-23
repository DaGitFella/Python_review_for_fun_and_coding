def generate_fibonacci_series(terms: int) -> None:
    """
    This function takes generates a fibonacci series.
    It takes the number of terms as a integer.
    It prints the series.
    """
    current = 1
    previous = 0

    for i in range(terms):
        print(previous, end=" ")
        next_number = previous + current
        previous = current
        current = next_number


generate_fibonacci_series(15)
