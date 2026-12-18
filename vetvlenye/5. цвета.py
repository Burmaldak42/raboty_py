c1 = input("Введите название первого цвета: ")
c2 = input("Введите название второго цвета: ")

colors = ("красный", "синий", "жёлтый")

if c1 not in colors or c2 not in colors:
    print("ошибка цвета")

elif c1 == c2:
    print(c1)

elif (c1 == "красный" and c2 == "синий") or (c1 == "синий" and c2 == "красный"):
    print("фиолетовый")

elif (c1 == "красный" and c2 == "желтый") or (c1 == "желтый" and c2 == "красный"):
    print("оранжевый")

else:
    print("зеленый")