def generate_reversed_right_angled_triangle_number_pattern(iterations: int) -> None:
    for rows in range(iterations, 0, -1):
        for number in range(rows, 0, -1):
            print(number, end=' ')
        print()


generate_reversed_right_angled_triangle_number_pattern(50)
