def find_common(list_1: list, list_2: list):
    """
    This function takes to lists and converts them to sets.
    It prints the common elements from them.
    """
    list_a = set(list_1)
    list_b = set(list_2)

    print('Common Elements:', list_a.intersection(list_b))


list_a = [1, 2, 3, 4, 5]
list_b = [4, 5, 6, 7, 8]

find_common(list_a, list_b)
