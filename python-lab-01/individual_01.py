x1 = float(input("x1: "))
y1 = float(input("y1: "))
x2 = float(input("x2: "))
y2 = float(input("y2: "))
x3 = float(input("x3: "))
y3 = float(input("y3: "))
x4 = float(input("x4: "))
y4 = float(input("y4: "))

area_123 = abs((x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)) / 2
area_134 = abs((x3 - x1) * (y4 - y1) - (y3 - y1) * (x4 - x1)) / 2
area = area_123 + area_134

print(f"Площадь: {area:.2f}")
