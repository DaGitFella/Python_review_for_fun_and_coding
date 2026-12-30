number_list = [1, 2, 3, 4, 5, 6]

evens: list[int] = []
odds: list[int] = []


for number in sorted(number_list):
    if number % 2 == 0:
        evens.append(number)

    else:
        odds.append(number)

custom_sorted_list = evens + odds
print('Segregated List:', custom_sorted_list)
