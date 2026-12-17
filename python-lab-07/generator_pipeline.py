def read_batches(batches):
    """Лениво выдать значения из каждой партии по порядку."""
    for batch in batches:
        yield from batch


def above_threshold(values, threshold):
    """Лениво выдать значения, строго превышающие порог."""
    for value in values:
        if value > threshold:
            yield value


def main():
    batches = [[18, 22], [], [20, 25, 21]]
    result = above_threshold(read_batches(batches), 20)
    print(f"Первый элемент: {next(result, None)}")
    print(f"Остаток: {list(result)}")
    print(f"После исчерпания: {list(result)}")
    print(f"Нет совпадений: {next(above_threshold(read_batches([[18], [], [20]]), 20), None)}")


if __name__ == "__main__":
    main()
