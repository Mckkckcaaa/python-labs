if __name__ == "__main__":
    sentence = input()
    letters = []
    for char in sentence:
        if char in "мн":
            letters.append(char)
    print(" ".join(letters) if letters else "Не найдено")
