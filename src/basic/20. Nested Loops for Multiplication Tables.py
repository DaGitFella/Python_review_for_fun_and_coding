from colorama import init
from termcolor import colored

init()


def generate_multiplication_grid(start_number: int = 1, stop_number: int = 10) -> None:
    """
    This function takes a starting and stop number and generates a mutiplication grid.
    The default numbers are 1 and 10.
    It prints the grid with neatly and organized space.
    """
    for i in range(start_number, stop_number + 1):
        print(f'{colored(i, "red")}', end=' ')
        for j in range(1, stop_number + 1):
            if j != 1:
                print(f'{i * j:4}', end=' ')
        print()


generate_multiplication_grid(2, 8)
