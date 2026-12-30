original_list = [1, 2, 2, 3, 4, 4, 4, 5]

sanitized_list = []

for item in original_list:
    if item not in sanitized_list:
        sanitized_list.append(item)

print('Unique list:', sanitized_list)
