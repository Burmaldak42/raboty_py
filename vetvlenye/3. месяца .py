month = int(input("Введите номер месяца: "))

if month == 2:
    print("В месяце дней: ", 28)
elif month == 4 or month == 6 or month == 9 or month == 11:
    print("В месяце дней: ", 30)
else:
    print("В месяце дней: ", 31)