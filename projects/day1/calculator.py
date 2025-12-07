# calculator.py
print("Простой калькулятор")

# Ваша задача: дописать функционал
num1 = float(input("Введите первое число: "))
num2 = float(input("Введите второе число: "))

print("\nВыберите операцию:")
print("1. Сложение")
print("2. Вычитание")
print("3. Умножение")
print("4. Деление")

choice = input("Ваш выбор (1-4): ")


# Ваш код здесь:
# 1. Сделайте if/elif/else для выбора операции
# 2. Выполните вычисление
# 3. Выведите результат в формате: "5.0 + 3.0 = 8.0"
# 4. Обработайте деление на ноль (if num2 == 0: ...)

# Преобразуем choice в число
choice = int(choice)

if choice == 1:
    result = num1 + num2
    operation = "+"
    print(f"{num1} {operation} {num2} = {result}")
elif choice == 2:
    result = num1 - num2
    operation = "-"
    print(f"{num1} {operation} {num2} = {result}")
elif choice == 3:
    result = num1 * num2
    operation = "*"
    print(f"{num1} {operation} {num2} = {result}")
elif choice == 4:
    if num2 != 0:
        result = num1 / num2
        operation = "/"
        print(f"{num1} {operation} {num2} = {result}")
    else:
        print(f"Ошибка: деление на ноль! ({num1} / {num2})")
else:
    print("Ошибка: неверный выбор операции")