def double_evens(data):
    """Создать список, удваивая чётные значения и сохраняя нечётные."""
    return list(map(lambda value: value * 2 if value % 2 == 0 else value, data))


def double_evens_loop(data):
    """Вычислить тот же результат с помощью обычного цикла."""
    result = []
    for value in data:
        if value % 2 == 0:
            result.append(2 * value)
        else:
            result.append(value)
    return result


def main():
    for data in ([-2, 3, 0, 5], [], [4], [2, 2, 1, 1], [-1, 0, 1]):
        original = data.copy()
        result = double_evens(data)
        print(f"{data} -> {result}")
        print(f"Решения совпали: {result == double_evens_loop(data)}")
        print(f"Исходный список не изменился: {data == original}")


if __name__ == "__main__":
    main()
