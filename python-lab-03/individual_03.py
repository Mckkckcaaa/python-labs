if __name__ == "__main__":
    sentence = input()
    letter = input()
    position = sentence.rfind("и")
    if position < 0:
        print("Вставка невозможна")
        result = sentence
    else:
        result = sentence[:position] + letter + sentence[position:]
    print(f"Результат: {result!r}")
