num_list = [1, 2, 3, 4, 5]
rotate_number = 2

rotated_list = num_list.copy()


for index, item in enumerate(num_list):
    rotated_list[index - rotate_number] = item

print(rotated_list)
