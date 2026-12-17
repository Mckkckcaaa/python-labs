def make_counter(start=0, step=1):
    """Вернуть функцию, на каждом вызове изменяющую собственный счётчик."""
    current = start

    def advance():
        nonlocal current
        current += step
        return current

    return advance


def main():
    first = make_counter(0, 2)
    second = make_counter(10, -1)
    state = {"A": 0, "B": 10}
    for key, counter in [("A", first), ("B", second), ("A", first), ("B", second), ("A", first)]:
        value = counter()
        state[key] = value
        print(f"{key}() = {value}; A = {state['A']}, B = {state['B']}")


if __name__ == "__main__":
    main()
