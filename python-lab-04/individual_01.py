from math import prod


if __name__ == "__main__":
    values = list(map(int, input().split()))
    if len(values) != 10:
        raise SystemExit("Ошибка: требуется ровно 10 элементов")

    product = 1
    count = 0
    for value in values:
        if value > 0 and value % 3 == 0:
            product *= value
            count += 1
    matching = [value for value in values if value > 0 and value % 3 == 0]
    print(f"Произведение: {product}")
    print(f"Количество: {count}")
    print(f"Проверка включением: {prod(matching)}, {len(matching)}")
