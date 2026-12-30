def merge_dicts(dict_1: dict, dict_2: dict):
    """
    This function takes two dicts.
    It returns a merge between them.
    """
    if not dict1 or not dict2:
        return False

    return dict_1 | dict_2


dict1 = {'name': 'Alice', 'age': 25}
dict2 = {'city': 'New York', 'job': 'Engineer'}

merged = merge_dicts(dict1, dict2)

print(merged)
