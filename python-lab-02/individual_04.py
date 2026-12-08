from math import exp

TOLERANCE = 1e-10


def exponential_series(x):
    index = 0
    term = total = 1.0
    while index < 1000:
        next_term = term * x / (index + 1)
        ratio_bound = abs(x) / (index + 2)
        remainder = abs(next_term) / (1 - ratio_bound)
        if remainder <= TOLERANCE:
            return total, index + 1, remainder
        if index + 1 == 1000:
            raise SystemExit("Ошибка: предел членов")
        index += 1
        term = next_term
        total += term


if __name__ == "__main__":
    x = float(input())
    if not -0.5 <= x <= 0.5:
        raise SystemExit("Ошибка: x вне [-0.5, 0.5]")
    approximation, count, bound = exponential_series(x)
    reference = exp(x)
    print(f"Результат: {approximation:.10f}")
    print(f"Членов: {count}")
    print(f"Оценка остатка: {bound:.3e}")
    print(f"Проверка math.exp: {reference:.10f}")
    print(f"Расхождение: {abs(approximation - reference):.3e}")
