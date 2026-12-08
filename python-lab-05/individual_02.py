def read_nonnegative(error_message):
    try:
        number = int(input())
    except (ValueError, EOFError):
        raise SystemExit(error_message) from None
    if number < 0:
        raise SystemExit(error_message)
    return number


if __name__ == "__main__":
    count = read_nonnegative("Ошибка: неверное количество записей")
    views = {}
    for _ in range(count):
        section = input().strip()
        if section:
            views[section] = views.get(section, 0) + 1
        else:
            print("Ошибка: пустое название. Запись пропущена.")
    threshold = read_nonnegative("Ошибка: неверный порог")

    ordered = dict(sorted(views.items()))
    selected = {
        section: value for section, value in ordered.items()
        if value >= threshold
    }
    print(f"Просмотры: {ordered}")
    print(f"Отбор: {selected}")
    if not selected:
        print("Совпадений нет")
    if views:
        print(f"Среднее: {sum(views.values()) / len(views):.2f}")
    else:
        print("Нет данных")
