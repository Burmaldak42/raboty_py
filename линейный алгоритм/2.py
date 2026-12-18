import math

#ввод в одну строку
x1, y1 = map(float, input("Координаты первой точки (x y): ").split())
x2, y2 = map(float, input("Координаты второй точки (x y): ").split())

distanciya = math.sqrt((x2 - x1) **2 + (y2 - y1)**2)

print(f"Расстояние между точками ({x1}, {y1}) и ({x2}, {y2}) = {distanciya:.2f}")
