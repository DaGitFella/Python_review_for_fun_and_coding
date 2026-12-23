def get_odd_numbers_from_list(number_array: list[int]) -> list[int]:
    return [n for n in number_array if n % 2 != 0]


def get_even_numbers_from_list(number_array: list[int]) -> list[int]:
    return [n for n in number_array if n % 2 == 0]


def split_list_in_odd_and_even(number_array: list[int]) -> None:
    even_numbers = get_even_numbers_from_list(number_array)
    odd_numbers = get_odd_numbers_from_list(number_array)

    print(f'Even Numbers: {even_numbers}')
    print(f'Odd Numbers: {odd_numbers}')


numbers = [12, 7, 34, 21, 5, 10, 8, 3, 19, 2]

split_list_in_odd_and_even(numbers)
