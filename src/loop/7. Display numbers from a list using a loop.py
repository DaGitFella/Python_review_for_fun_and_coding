numbers = [12, 75, 150, 180, 145, 525, 50]

break_number = 500
skip_number = 150

for number in numbers:
    if number > break_number:
        break

    if number > skip_number:
        continue

    if number % 5 == 0:
        print(number)
