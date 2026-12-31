from functools import lru_cache


@lru_cache(maxsize=None)
def fib(n):
    """
    checa todas as recursões até o critério de parada (n == 2)
    começa a computar a soma começando do critério de parada fib(2)

    Args:
        n (int): number of terms

    Returns:
       int: the final term
    """
    if n < 0:
        return 'Number of terms cannot be negative.'

    if n < 2:  # noqa
        return n

    return fib(n - 1) + fib(n - 2)


print(fib(50))
print(fib.cache_info())
