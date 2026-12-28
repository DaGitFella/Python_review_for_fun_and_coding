def generate_right_angled_triangle_number_pattern(iterations: int) -> None:
    for rows in range(1, iterations + 1):
        for number in range(1, rows + 1):
            print(number, end=' ')
        print()


generate_right_angled_triangle_number_pattern(5)
