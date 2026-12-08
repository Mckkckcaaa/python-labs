if __name__ == "__main__":
    a = float(input())
    b = float(input())
    c = float(input())

    largest = a
    if b > largest:
        largest = b
    if c > largest:
        largest = c
    text = str(int(largest)) if largest.is_integer() else f"{largest:.6f}"
    print(f"Наибольшее число: {text}")
