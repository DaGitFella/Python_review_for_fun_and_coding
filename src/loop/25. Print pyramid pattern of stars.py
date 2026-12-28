rows = 5

for row in range(rows + 1):
    for column in range(row):
        print('*', end=' ')

    print()

for row in range(rows - 1, 0, -1):
    for column in range(row):
        print('*', end=' ')
    print()
