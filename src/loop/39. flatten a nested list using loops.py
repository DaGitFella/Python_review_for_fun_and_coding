nested_list = [[10, 20], [30, 40], [50, 60]]

simplified_list = []

for sublist in nested_list:
    for item in sublist:
        simplified_list.append(item)

print(simplified_list)
