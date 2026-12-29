def sum_of_series_with_n_terms(n_terms: int) -> int:
    total = 0
    number = 0

    for term in range(0, n_terms + 1):
        total += number
        number += 2 * 10**term
    return total


sum_of_n_terms = sum_of_series_with_n_terms(5)
print(sum_of_n_terms)
