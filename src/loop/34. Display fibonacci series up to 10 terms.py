n_terms = 10

current = 0
previous = 0
next_number = 1

for number in range(n_terms):
    print(current, end=' ')
    current = next_number
    next_number = current + previous
    previous = current
    
