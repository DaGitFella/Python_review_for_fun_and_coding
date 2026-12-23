def check_leap_year(year: int):
    """
    This function takes takes a year as a integer greater than 0.
    It checks if the year is a leap year.
    It returns a message.
    """
    if year < 0:
        return 'invalid year'

    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return f'{year} is a leap year'

    return f'{year} is not a leap year'


print(check_leap_year(-1))
