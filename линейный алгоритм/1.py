seat_number = int(input('Введите номер места: '))
print("Ваше купе номер: ", (seat_number - 1) // 4 + 1)