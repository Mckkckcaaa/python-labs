import sys
from functools import lru_cache


def factorial(number):
    """Вернуть факториал неотрицательного целого number."""
    if number < 0:
        raise ValueError("Ожидается неотрицательное число")
    if number == 0:
        return 1
    return number * factorial(number - 1)


def fib_plain(number):
    """Вернуть число Фибоначчи с неотрицательным индексом прямой рекурсией."""
    if number < 2:
        return number
    return fib_plain(number - 1) + fib_plain(number - 2)


@lru_cache(maxsize=None)
def fib_cached(number):
    """Вернуть число Фибоначчи с неотрицательным индексом, кешируя результаты."""
    if number < 2:
        return number
    return fib_cached(number - 1) + fib_cached(number - 2)


def fib_iterative(number):
    """Вернуть число Фибоначчи с неотрицательным индексом циклом."""
    previous, current = 0, 1
    for _ in range(number):
        previous, current = current, previous + current
    return previous


def main():
    """Считать число 0–20 и сравнить способы вычисления."""
    try:
        number = int(input("n от 0 до 20: "))
    except (ValueError, EOFError):
        print("Ошибка: требуется целое число")
        return 1
    if not 0 <= number <= 20:
        print("Ошибка: допустимы значения от 0 до 20")
        return 1
    fib_cached.cache_clear()
    plain = fib_plain(number)
    cached = fib_cached(number)
    iterative = fib_iterative(number)
    print(f"Факториал: {factorial(number)}")
    print(f"Фибоначчи: {plain}, {cached}, {iterative}")
    print(f"Результаты совпали: {plain == cached == iterative}")
    print(f"Кеш: {fib_cached.cache_info()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
