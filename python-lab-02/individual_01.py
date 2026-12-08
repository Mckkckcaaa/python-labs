if __name__ == "__main__":
    count = int(input())
    if count < 0:
        raise SystemExit("Ошибка: количество должно быть неотрицательным")
    last_digit = count % 10
    last_two = count % 100
    if 11 <= last_two <= 14:
        noun = "карандашей"
    elif last_digit == 1:
        noun = "карандаш"
    elif 2 <= last_digit <= 4:
        noun = "карандаша"
    else:
        noun = "карандашей"
    print(f"Я купил {count} {noun}")
