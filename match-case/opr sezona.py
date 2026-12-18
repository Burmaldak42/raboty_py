m = int(input("Введите номер месяца (от 1 до 12): "))

match m:
    case 12 | 1 | 2:
        s = "Зима"
        emoji = "❄️"
    case 3 | 4 | 5:
        s = "Весна"
        emoji = "🌸"
    case 6 | 7 | 8:
        s = "Лето"
        emoji = "☀️"
    case 9 | 10 | 11:
        s = "Осень"
        emoji = "🍂"
    case _:
        s = None

if s:
    print(("Месяц №", m, " — это"), s, emoji)
else:
    print("Ошибка: введите целое число от 1 до 12.")