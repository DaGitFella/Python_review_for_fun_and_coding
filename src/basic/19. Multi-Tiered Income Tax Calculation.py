def complex_income_tax_calculation(income: float) -> float:
    """
    This function takes a income and calculates the taxes to pay
    based on three brackets.
    If the income is 10k or less, no taxes are paid.
    For the next 10k, 10% is paid for the remaining income that's greater than 10k.
    For values greater than 20k, 20% is paid for the remaining income.
    It returns the amount of tax to pay.
    """
    tax_to_pay = 0

    first_tax_bracket = 10000
    second_tax_bracket = 20000

    if income <= first_tax_bracket:
        tax_to_pay += 0

    if income <= second_tax_bracket:
        tax_to_pay += (income - 10000) * 0.1

    if income > second_tax_bracket:
        tax_to_pay += 10000 * 0.1
        remaining_income = income - 20000
        tax_to_pay += remaining_income * 0.2

    return tax_to_pay


income = 45000
print('Given income:', income)
print(f'Tax to pay: {complex_income_tax_calculation(income)}')
