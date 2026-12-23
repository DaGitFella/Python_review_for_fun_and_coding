numbers = 20

prime_numbers = []

for number in range(2, numbers + 1):
    for divisor in range(2, numbers + 1):
        if number % divisor == 0 and number != divisor:
            break
    else:
        prime_numbers.append(number)

alternate_primes = prime_numbers[::2]
print(alternate_primes)
