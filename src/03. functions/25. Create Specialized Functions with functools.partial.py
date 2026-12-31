from functools import partial


def power(base: int, exponent: int) -> int:
    return base**exponent


square = partial(power, exponent=2)
cube = partial(power, exponent=3)
parse_binary = partial(int, base=2)

print(square(7), cube(3))
print(parse_binary('1011'))
