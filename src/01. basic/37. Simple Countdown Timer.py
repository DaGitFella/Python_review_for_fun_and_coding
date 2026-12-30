import time

start_count = int(input('type the countdown number: '))

while start_count > 0:
    print(start_count, end=' ', flush=True)

    time.sleep(1)

    start_count -= 1

print('Blast off!', end=' ')
