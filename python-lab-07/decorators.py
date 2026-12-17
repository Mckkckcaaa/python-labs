from functools import wraps
from time import perf_counter


def timed(label):
    """Создать декоратор, измеряющий длительность каждого вызова."""
    def decorate(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            started = perf_counter()
            try:
                return function(*args, **kwargs)
            finally:
                elapsed = perf_counter() - started
                print(f"{label}: {elapsed:.6f} с")

        return wrapper

    return decorate


@timed("Деление")
def ratio(numerator, denominator=1):
    """Вернуть частное числителя и знаменателя."""
    return numerator / denominator


def main():
    print(f"Результат: {ratio(9, denominator=3)}")
    try:
        ratio(9, denominator=0)
    except ZeroDivisionError:
        print("ZeroDivisionError дошло до вызывающего кода")
    print(f"Имя: {ratio.__name__}; документация: {ratio.__doc__}")


if __name__ == "__main__":
    main()
