from collections.abc import Callable


def multiplication(number_1: float, number_2: float) -> float:
    return number_2 * number_1


def add(number_1: float, number_2: float) -> float:
    return number_1 + number_2


def apply_operation(
    func: Callable[[float, float], float], number_1: float, number_2: float
) -> float:
    return func(number_1, number_2)


apply_sum = apply_operation(add, 5, 3)
apply_multiplication = apply_operation(multiplication, 5, 3)

print('Addition result:', apply_sum)
print('Multiplication result:', apply_multiplication)
