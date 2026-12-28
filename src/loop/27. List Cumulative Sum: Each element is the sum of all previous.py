numbers = [1, 2, 3, 4]

culmulative_sum = 0

culmulative_list = []

for number in numbers:
    culmulative_sum += number
    culmulative_list.append(culmulative_sum)

print('Culmulative sum:', culmulative_list)
