import math
import sys


def rectangle_area(width, height):
    """Вернуть площадь прямоугольника по положительным ширине и высоте."""
    return width * height


def triangle_area(base, height):
    """Вернуть площадь треугольника по положительным основанию и высоте."""
    return base * height / 2


def circle_area(radius):
    """Вернуть площадь круга по положительному радиусу."""
    return math.pi * radius ** 2


def cylinder_areas(radius, height):
    """Вернуть боковую и полную площади цилиндра по радиусу и высоте."""
    lateral = 2 * math.pi * radius * height
    return lateral, lateral + 2 * circle_area(radius)


def read_size(label):
    """Считать конечный положительный размер или вызвать ValueError."""
    value = float(input(f"{label}: "))
    if not math.isfinite(value) or value <= 0:
        raise ValueError("Размер должен быть конечным положительным числом")
    return value


def main():
    """Выбрать фигуру, считать размеры и вывести площадь."""
    try:
        shape = input("Фигура (rectangle, triangle, circle, cylinder): ").strip().casefold()
        match shape:
            case "rectangle":
                result = rectangle_area(read_size("Ширина"), read_size("Высота"))
            case "triangle":
                result = triangle_area(read_size("Основание"), read_size("Высота"))
            case "circle":
                result = circle_area(read_size("Радиус"))
            case "cylinder":
                lateral, total = cylinder_areas(read_size("Радиус"), read_size("Высота"))
                print(f"Боковая: {lateral:.2f}; полная: {total:.2f}")
                return 0
            case _:
                raise ValueError("Неизвестная фигура")
    except (ValueError, EOFError, OverflowError) as error:
        print(f"Ошибка: {error}")
        return 1
    print(f"Площадь: {result:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
