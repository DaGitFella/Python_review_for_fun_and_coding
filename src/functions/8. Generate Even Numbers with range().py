def even_list_generator(start: int, end: int) -> list[int]:
    even_list: list[int] = list(range(start, end, 2))

    return even_list


case_1 = even_list_generator(4, 30)
print(case_1)
case_2 = even_list_generator(2, 15)
print(case_2)
