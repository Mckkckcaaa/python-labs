def notify(message, *users, **options):
    """Сформировать строки уведомлений без отправки и печати."""
    unknown = options.keys() - {"prefix", "suffix", "uppercase"}
    if unknown:
        raise ValueError(f"Неизвестная настройка: {sorted(unknown)[0]}")

    prefix = options.get("prefix", "")
    suffix = options.get("suffix", "")
    uppercase = options.get("uppercase", False)
    if not all(isinstance(value, str) for value in (message, prefix, suffix, *users)):
        raise TypeError("Сообщение, получатели, префикс и суффикс должны быть строками")
    if not isinstance(uppercase, bool):
        raise TypeError("Параметр uppercase должен иметь тип bool")

    text = prefix + message + suffix
    if uppercase:
        text = text.upper()
    return [f"{text} -> {user}" for user in users]


def main():
    print(notify("Готово", "Анна", prefix="[INFO] ", uppercase=True))
    print(notify("Начало", "Игорь", "Олег", suffix="!"))
    print(notify("Без получателей"))


if __name__ == "__main__":
    main()
