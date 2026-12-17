import math
import sys


def median(*values):
    """Вернуть медиану конечных int и float (кроме bool), None для пустого ввода."""
    if not values:
        return None
    for value in values:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("Ожидаются вещественные числа, не bool")
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError("Числа должны быть конечными")
    ordered = sorted(values)
    middle, odd = divmod(len(ordered), 2)
    if odd:
        return ordered[middle]
    left, right = ordered[middle - 1], ordered[middle]
    if isinstance(left, int) and isinstance(right, int):
        return (left + right) / 2
    total = left + right
    return total / 2 if math.isfinite(total) else left / 2 + right / 2


def main():
    """Считать числа в одной строке и вывести медиану."""
    try:
        numbers = [float(part) for part in input("Числа через пробел: ").split()]
        result = median(*numbers)
    except (TypeError, ValueError, OverflowError, EOFError) as error:
        print(f"Ошибка: {error}")
        return 1
    print("Нет данных" if result is None else f"Медиана: {result:g}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
