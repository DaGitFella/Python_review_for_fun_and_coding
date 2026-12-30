matrix = [[10, 20], [30, 40], [50, 60]]
target = 60

for row, sublist in enumerate(matrix):
    for column, item in enumerate(sublist):
        if item == target:
            print(f'Target {target} found at Row: {row}, Column: {column}')
            break
