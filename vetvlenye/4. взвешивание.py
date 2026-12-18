weight = int(input("Введите вес: "))

if weight < 60:
    print("Легкий вес")

elif weight < 64:
    print("Первый полусредний вес")

elif weight < 69:
    print("Полусредний вес")

else:
    print("Другая весовая категория")