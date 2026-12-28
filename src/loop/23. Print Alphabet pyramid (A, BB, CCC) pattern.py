def generate_alphabet_pyramid(rows: int) -> None:
    ascii_value = 65

    for row in range(rows):
        for repeat in range(row + 1):
            letter = chr(ascii_value + row)
            print(letter, end=' ')
        print()


generate_alphabet_pyramid(6)
