from typing import Union

Num = Union[int, float]


def find_max_number(number_list: list[Num]) -> float:
    largest_number = 0

    for number in number_list:
        largest_number = max(largest_number, number)

    return largest_number


number_list: list[Num] = [4, 6, 8, 24, 12, 2, 24.5]

largest_number_from_list = find_max_number(number_list)

print(largest_number_from_list)
