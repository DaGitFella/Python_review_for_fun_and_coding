def generate_hollow_square_pattern(square_size: int) -> None:
    for row in range(square_size):
        for column in range(square_size):
            if row in {0, square_size - 1}:
                print('*', end=' ')

            elif column in {0, square_size - 1}:
                print('*', end=' ')

            else:
                print(' ', end=' ')

        print()


generate_hollow_square_pattern(5)
