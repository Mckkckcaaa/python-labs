def to_binary(n):
    """Вернуть двоичную запись целого числа от 0 до 10**12."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("Ожидается целое число")
    if not 0 <= n <= 10**12:
        raise ValueError("Число должно принадлежать диапазону от 0 до 10**12")
    if n < 2:
        return str(n)
    quotient, remainder = divmod(n, 2)
    return to_binary(quotient) + str(remainder)


def main():
    for value in (0, 1, 13, 2**39, 10**12):
        print(f"{value} -> {to_binary(value)}")


if __name__ == "__main__":
    main()
