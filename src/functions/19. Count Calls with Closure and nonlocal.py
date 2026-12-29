from collections.abc import Callable


def make_counter(start: int = 0) -> Callable:
    count = start

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


counter_a = make_counter()
counter_b = make_counter()

print(counter_a(), counter_a(), counter_a())
print(counter_b())
