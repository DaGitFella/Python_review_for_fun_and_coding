import functools


def repeat(times: int):
    def repeat_calls(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(times)]

        return wrapper

    return repeat_calls


@repeat(times=3)
def greet(name: str):
    return f'Hello, {name}!'


print(greet('ana'))
