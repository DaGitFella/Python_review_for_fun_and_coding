buggy = [lambda x: x * i for i in range(1, 4)]

buggy_list = []
for i in buggy:
    buggy_list.append(i(10))

print('Buggy:', buggy_list)
