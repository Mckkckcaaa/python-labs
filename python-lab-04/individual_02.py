if __name__ == "__main__":
    values = list(map(float, input().split()))
    if not values:
        raise SystemExit("Ошибка: список пуст")
    lower = float(input())
    upper = float(input())
    if lower > upper:
        raise SystemExit("Ошибка: нижняя граница больше верхней")

    min_index = min(range(len(values)), key=lambda index: abs(values[index]))
    first_negative = next(
        (index for index, value in enumerate(values) if value < 0), None
    )
    print(f"Индекс первого минимального модуля: {min_index}")
    if first_negative is None:
        print("Недостаточно граничных элементов")
    else:
        total = sum(abs(value) for value in values[first_negative + 1:])
        print(f"Сумма модулей после первого отрицательного: {total:g}")
    filtered = [value for value in values if not lower <= value <= upper]
    print(f"Исходный список: {values}")
    print(f"Преобразованный список: {filtered}")
