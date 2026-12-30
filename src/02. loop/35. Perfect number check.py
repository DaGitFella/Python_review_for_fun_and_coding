def check_for_perfect_number(num: int) -> None:

    divisors = []

    check_range = (num // 2) + 1

    for number in range(1, check_range):
        if num % number == 0:
            divisors.append(number)

    total = sum(divisors)

    if total == num:
        divisor_sum_string = ' + '.join(map(str, divisors))
        print(f'{num} is a perfect Number ({divisor_sum_string} = {total})')
        raise SystemExit(1)

    print(f'{num} is not a perfect number')


check_for_perfect_number(6)
