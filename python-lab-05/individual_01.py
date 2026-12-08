from string import ascii_lowercase

UNIVERSE = set(ascii_lowercase)
VARIANT = ("abhkor", "bghls", "klz", "gjpquv")


def calculate(a, b, c, d):
    if not (a | b | c | d) <= UNIVERSE:
        raise ValueError("Элементы должны быть строчными латинскими буквами")
    x = (a & c) | b
    y = ((UNIVERSE - a) & (UNIVERSE - b)) - (c | d)
    return x, y


if __name__ == "__main__":
    x, y = calculate(*(set(chars) for chars in VARIANT))
    print(f"X: {sorted(x)}")
    print(f"Y: {sorted(y)}")
