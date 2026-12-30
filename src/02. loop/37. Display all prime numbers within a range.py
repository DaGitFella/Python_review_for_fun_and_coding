def check_for_primes_in_range(start: int, end: int) -> None:
    print(f'Prime numbers between {start} and {end} are: ')
    for number in range(start, end + 1):
        if number == 1:
            continue

        final_divisor = (number // 2) + 1

        for divisor in range(2, final_divisor):
            if number % divisor == 0:
                break
        else:
            print(number)


check_for_primes_in_range(25, 50)
