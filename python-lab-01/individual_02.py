number = int(input("Введите четырёхзначное число: "))

last_digit = number % 10
remaining_digits = number // 10
shifted_number = last_digit * 1000 + remaining_digits

print(f"Результат: {shifted_number}")
