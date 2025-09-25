print("№1. Таблица умножания.")
n = int(input("Введите число: "))
for i in range(1, 11):
    print(f"{n}*{i}={n * i}")
print("="*30, '\n')

print("№2. Валюты.")
print("Конвертер валют")
print("1. Рубли в доллары")
print("2. Рубли в евро")
print("3. Доллары в рубли")
print("4. Евро в рубли")

choice = input("Выберите операцию (1-4): ")

if choice == "1":
    rub = float(input("Введите сумму в рублях: "))
    print("В долларах:", rub / 90)
elif choice == "2":
    rub = float(input("Введите сумму в рублях: "))
    print("В евро:", rub / 100)
elif choice == "3":
    usd = float(input("Введите сумму в долларах: "))
    print("В рублях:", usd * 90)
elif choice == "4":
    eur = float(input("Введите сумму в евро: "))
    print("В рублях:", eur * 100)
else:
    print("Неверный выбор")
print("="*30)

print("№3. Угадай число.")
print("Введите границы диапазона:")
start = int(input("Начало диапазона: "))
end = int(input("Конец диапазона: "))

if start > end:
    start, end = end, start
    print(f"Диапазон автоматически изменен на [{start}, {end}]")

number = int(input("Введите число: "))

while number < start or number > end:
    print(f"Число {number} находится вне диапазона [{start}, {end}]")
    number = int(input("Пожалуйста, введите число заново: "))

print(f"\nДиапазон чисел с выделенным числом {number}:")
for i in range(start, end + 1):
    if i == number:
        print(f"!{i}!", end=" ")
    else:
        print(i, end="")

print('\n', "="*30, '\n')

print("№4. Угадай число.")
import random
import time

hidden = random.randint(1, 500)
attempts = 0
start_time = time.time()

print("Я загадал число от 1 до 500. Попробуй угадать!")
print("Введи 0, чтобы сдаться.")

while True:
    guess = int(input("Ваш вариант: "))
    attempts += 1

    if guess == 0:
        print(f"Вы сдались. Загаданное число было: {hidden}")
        break
    elif guess == hidden:
        end_time = time.time()
        duration = round(end_time - start_time, 2)
        print(f"Поздравляю! Вы угадали за {attempts} попыток.")
        print(f"Затрачено времени: {duration} секунд.")
        break
    elif guess < hidden:
        print("Загаданное число больше.")
    else:
        print("Загаданное число меньше.")
input("="*10)