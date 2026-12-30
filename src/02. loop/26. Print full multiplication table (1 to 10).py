target_number = 10

for row in range(1, target_number + 1):
    for column in range(1, target_number + 1):
        print(row * column, end='\t')
    print()
