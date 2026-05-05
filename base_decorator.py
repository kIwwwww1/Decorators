# Базовый декоратор

from typing import Callable
import time


def deco(func: Callable):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter() - start

        print(f'Время выполнения {end:.4}')
        return result
    return wrapper



@deco
def test_func(user_name: str) -> str:
    time.sleep(0.5)
    return f'Привет {user_name}'


print(test_func('Danil'))