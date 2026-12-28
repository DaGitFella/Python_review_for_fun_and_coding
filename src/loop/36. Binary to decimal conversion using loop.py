def binary_to_int(binary_str: str) -> int:
    decimal_number = 0

    reversed_string = binary_str[::-1]

    for number, index in enumerate(reversed_string):
        decimal_number += number + (2 ** int(index))

    return decimal_number


to_decimal = binary_to_int('1101')

print(f'Decimal value: {to_decimal}')
