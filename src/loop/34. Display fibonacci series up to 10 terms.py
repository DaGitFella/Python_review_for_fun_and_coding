import time

n_terms = 100

current = 0
previous = 0
next_number = 1

for number in range(n_terms):
    print(current, end=' ', flush=True)
    current = next_number
    next_number = current + previous
    previous = current
    time.sleep(0.1)
