from functools import wraps


MORSE = {
    "а": ".-", "б": "-...", "в": ".--", "г": "--.", "д": "-..",
    "е": ".", "ё": ".", "ж": "...-", "з": "--..", "и": "..",
    "й": ".---", "к": "-.-", "л": ".-..", "м": "--", "н": "-.",
    "о": "---", "п": ".--.", "р": ".-.", "с": "...", "т": "-",
    "у": "..-", "ф": "..-.", "х": "....", "ц": "-.-.", "ч": "---.",
    "ш": "----", "щ": "--.-", "ъ": "--.--", "ы": "-.--", "ь": "-..-",
    "э": "..-..", "ю": "..--", "я": ".-.-",
}


def morse_decorator(function):
    """Преобразовать результат исходной функции из строки в азбуку Морзе."""

    @wraps(function)
    def wrapper(*args, **kwargs):
        normalized = function(*args, **kwargs)
        if not isinstance(normalized, str):
            return None
        try:
            return " / ".join(
                " ".join(MORSE[letter] for letter in word)
                for word in normalized.split()
            )
        except KeyError:
            return None

    return wrapper


@morse_decorator
def normalize(text):
    """Привести буквы к нижнему регистру и нормализовать пробелы."""
    if not isinstance(text, str):
        return None
    return " ".join(text.lower().split())


def main():
    for text in ("  Кот\t и  ёж ", "  ", "Да!", 17):
        print(f"{text!r} -> {normalize(text)!r}")


if __name__ == "__main__":
    main()
