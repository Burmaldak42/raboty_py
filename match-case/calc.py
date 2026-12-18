num1 = float(input("Введите первое число: "))
oper = input("Введите операцию (+, -, *, /): ")
num2 = float(input("Введите второе число: "))


match oper:
    case "+":
        print(num1, "+", num2, "=", num1+num2)
    case "-":
        print(num1, "-", num2, "=", num1-num2)
    case "*":
        print(num1, "*", num2, "=", num1*num2)
    case "/":
        if num2 == 0:
            print("Ошибка: деление на ноль.")
        else:
            print(num1,"/", num2, "=", num1/num2)
    case _:
        print("Ошибка! опечатка в символе операции")