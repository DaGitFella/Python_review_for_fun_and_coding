import functools


def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # This code runs before the call
        print(f'Calling {func.__name__} with {args} {kwargs}')
        result = func(*args, **kwargs)
        # This code runs after the call
        print(f'{func.__name__} returned {result}')
        return result

    return wrapper


@log_calls
def add(a: int, b: int) -> int:
    """Return the sum of a and b."""
    return a + b


add(3, 5)
add(10, b=20)
print(f'{add.__name__} - {add.__doc__}')
