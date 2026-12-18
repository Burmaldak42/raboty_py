name = input("Введите ваше имя: ")
age = int(input("Введите ваш возраст: "))
FavItems = input("Введите любимые предметы (через запятую): ")

FavItems = [item.strip() for item in FavItems.split(",")]

student = {
    "name": name,
    "age": age,
    "Items": FavItems
}

print("═" * 38)
print("-* АНКЕТА СТУДЕНТА *-")
print("═" * 38)
print(f"▸ Имя: {name}")
print(f"▸ Возраст: {age}")
print(f"▸ Любимые предметы: {FavItems}")
print("─" * 38)
print(r"""
      🎓  Успехов в учёбе!  🎓
""")
print("═" * 38)