from termcolor import colored


def generate_collatz_conjecture(number: int) -> None:

    if number <= 0:
        print("Can't generate sequence for negative numbers or zero")
        raise SystemExit(1)

    print(colored(number, 'blue'), end='')
    while number != 1:
        if number % 2 == 0:
            number //= 2

        else:
            number = int((number * 3) + 1)

        if number != 1:
            print(f', {number}', end='')

        if number == 1:
            print(f', {colored(number, "red")}', end='')


generate_collatz_conjecture(6)
