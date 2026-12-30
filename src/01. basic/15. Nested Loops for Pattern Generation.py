def pattern_generation(rows: int):
    """
    This function generates a pattern of asterisks based on the given number of rows.
    It prints the pattern to the console.
    """
    print(f'Generating pattern with {rows} rows... \n')

    for i in range(1, rows + 1):
        for j in range(i):
            print(i, end=' ')
        print()  # Move to the next line after each row


pattern_generation(5)
