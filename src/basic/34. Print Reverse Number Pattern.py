rows = 5

for i in reversed(range(1, rows + 1)):
    for j in reversed(range(1, i + 1)):
        print(j, end=' ')
    print()
