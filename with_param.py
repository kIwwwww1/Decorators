# с парам. декоратор

from typing import Callable
import time
from functools import wraps


def deco(sleep_t: int):
    def wrapper(func: Callable):
        @wraps(func)
        def inner(*args, **kwargs):
            time.sleep(sleep_t)
            result = func(*args, **kwargs)
            print(f'Время выполнения: {sleep_t}')
            return result
        return inner
    return wrapper



@deco(2)
def test_func(user_name: str) -> str:
    return f'Привет {user_name}'


print(test_func('Danil'))