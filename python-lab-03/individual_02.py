if __name__ == "__main__":
    text = input()
    errors = []
    for fragment in text.split():
        word = fragment.strip('.,!?;:«»"()')
        normalized = word.casefold()
        if "жы" in normalized or "шы" in normalized:
            errors.append(word)
    print(" ".join(errors) if errors else "Ошибок нет")
