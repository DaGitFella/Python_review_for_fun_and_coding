from colorama import init
from termcolor import colored

init()


def exponent(base: int, exp: int) -> None:
    """
    This function takes a base and a expoent as arguments.
    It returns the result of a exponential calculation.
    """
    
    result = base

    for i in range(exp - 1):
        result *= base

    print(
        f'{colored(base, "red")} raised to the power of {colored(exp, "red")} is\
 {colored(result, "red")}'
    )


exponent(5, 2)
