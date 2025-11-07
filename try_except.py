#Ошибки и исключения (try/except)
#Задание 1. Деление чисел
#try:
#    a = float(input("Введите первое число: "))
#    b = float(input("Введите второе число: "))
#    result = a / b
#    print(f"Результат деления: {result}")
#except ZeroDivisionError:
#    print("Ошибка: деление на ноль невозможно.")

#Задание 2. Преобразование строки в число
#try:
#    num = int(input("Введите число: "))
#    print(f"Вы ввели число: {num}")
#except ValueError:
#    print("Ошибка: введено не число.")

#Задание 3. Чтение файла
#try:
#    with open("data.txt", "r") as file:
#        content = file.read()
#        print(content)
#except FileNotFoundError:
#    print("Файл не найден.")

#Задание 4. Индекс списка
#lst = [10, 20, 30, 40, 50]
#try:
#    index = int(input("Введите индекс (0-4): "))
#    print(f"Элемент списка: {lst[index]}")
#except IndexError:
#    print("Ошибка: индекс вне диапазона.")
#except ValueError:
#    print("Ошибка: введён не целочисленный индекс.")

#Задание 5. Математические операции
#try:
#    a = float(input("Введите первое число: "))
#    b = float(input("Введите второе число: "))
#    op = input("Введите операцию (+, -, *, /): ")
#    if op == '+':
#        print(f"Результат: {a + b}")
#    elif op == '-':
#        print(f"Результат: {a - b}")
#    elif op == '*':
#        print(f"Результат: {a * b}")
#    elif op == '/':
#        if b == 0:
#            print("Ошибка: деление на ноль невозможно.")
#        else:
#            print(f"Результат: {a / b}")
#    else:
#        print("Ошибка: неизвестная операция.")
#except ValueError:
#    print("Ошибка: введено не число.")

#Задание 6. Конвертация в float с повтором
#while True:
#    s = input("Введите число с плавающей запятой: ")
#    try:
#        val = float(s)
#        print(f"Вы ввели число: {val}")
#        break
#    except ValueError:
#        print("Ошибка: введено не число с плавающей запятой. Попробуйте ещё раз.")

#Задание 7. Словарь и ключ
#d = {"a": 1, "b": 2, "c": 3}
#key = input("Введите ключ (a, b, c): ")
#try:
#    print(f"Значение: {d[key]}")
#except KeyError:
#    print("Ошибка: такого ключа нет в словаре.")

#Задание 8. Деление внутри функции
#def safe_divide(a, b):
#    try:
#        return a / b
#    except ZeroDivisionError:
#        return "Ошибка: деление на ноль."
#    except TypeError:
#        return "Ошибка: неверные типы данных."

#print(safe_divide(10, 2))
#print(safe_divide(10, 0))
#print(safe_divide(10, "2"))

#Задание 9. Работа с файлом и числом
#filename = input("Введите имя файла: ")
#try:
#    with open(filename, "r") as f:
#        content = f.read().strip()
#        num = int(content)
#        print(f"Число из файла: {num}")
#except FileNotFoundError:
#    print("Ошибка: файл не найден.")
#except ValueError:
#    print("Ошибка: содержимое файла не является числом.")

# Задание 10. Обработка нескольких исключений
# try:
#    user_input = input("Введите число: ")
#    num = float(user_input)
#    result = 100 / num
#    print(int(result))
# except ZeroDivisionError:
#     print("Ошибка: деление на ноль невозможно.")
# except ValueError:
#     print("Ошибка: введено не число."

