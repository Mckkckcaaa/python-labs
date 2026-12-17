def make_parity_filter(remove="even"):
    """Создать фильтр чётности; для неизвестного режима вернуть None."""
    if not isinstance(remove, str) or remove not in ("even", "odd"):
        return None

    def keep_values(values):
        """Вернуть новый список либо None при некорректном вводе."""
        if not isinstance(values, list):
            return None
        if any(
            not isinstance(value, int) or isinstance(value, bool) or abs(value) > 10**6
            for value in values
        ):
            return None

        removed_remainder = 0 if remove == "even" else 1
        return [value for value in values if value % 2 != removed_remainder]

    return keep_values


def main():
    remove_even = make_parity_filter()
    remove_odd = make_parity_filter("odd")
    source = [-2, 3, 0, 3, 6]
    print(f"Исходный список: {source}")
    print(f"Без чётных: {remove_even(source)}")
    print(f"Без нечётных: {remove_odd(source)}")
    print(f"Повторный вызов первого фильтра: {remove_even(source)}")
    print(f"Исходный список после вызовов: {source}")


if __name__ == "__main__":
    main()
