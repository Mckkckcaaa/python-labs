if __name__ == "__main__":
    values = tuple(map(int, input().split()))
    for index in range(1, len(values)):
        if values[index] < values[index - 1]:
            print(f"Не упорядочен. Индекс первого нарушения: {index}")
            break
    else:
        print("Кортеж упорядочен по неубыванию")
