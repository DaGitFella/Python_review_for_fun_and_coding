def get_even_numbers_from_list(number_array: list[int]) -> list[int]:
    """
    This function takes a list of integers and extracts even numbers from it
    It returns a list of all even numbers found.
    """
    return [number for number in number_array if number % 2 == 0]


def get_odd_numbers_from_list(number_array: list[int]) -> list[int]:
    """
    This function takes a list of integers and extracts odd numbers from it
    It returns a list of all odd numbers found.
    """
    return [number for number in number_array if number % 2 != 0]


def merge_odd_and_even_number_from_lists(
    list1: list[int], list2: list[int]
) -> list[int]:
    """
    This function takes two lists of integers and extracts odd numbers from the first
    and even numbers from the second.
    It returns a merged list of these numbers.
    """
    merged_list = get_odd_numbers_from_list(list1) + get_even_numbers_from_list(list2)
    return merged_list


list1 = [10, 20, 25, 30, 35]
list2 = [40, 45, 60, 75, 90]

print(f'merges_list: {merge_odd_and_even_number_from_lists(list1, list2)}')
