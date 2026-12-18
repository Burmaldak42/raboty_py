import math
R = float(input("Введите радиус цилиндра: "))
h = float(input("Введите высоту цилиндра: "))
p = float(input("Введите плотность материала: "))

V = math.pi * ((R * 2) * h)
m = p * V
S = math.pi * (R * 2)

print("Объём:", V)
print("Масса:", m)
print("Площадь основания:", S)
