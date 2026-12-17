from itertools import islice


def repeat_cycle(values, rounds):
    """Лениво выдать заданное количество повторов списка."""
    if (
        not isinstance(values, list)
        or not isinstance(rounds, int)
        or isinstance(rounds, bool)
        or rounds < 0
        or any(
            not isinstance(value, int) or isinstance(value, bool) or abs(value) > 10**6
            for value in values
        )
    ):
        yield None
        return

    if not values:
        return
    for _ in range(rounds):
        yield from values


def main():
    print(list(repeat_cycle([1, 2], 3)))
    print(list(islice(repeat_cycle([4, 8], 10**30), 5)))
    print(list(repeat_cycle([], 3)))
    print(list(repeat_cycle([1, True], 3)))


if __name__ == "__main__":
    main()
