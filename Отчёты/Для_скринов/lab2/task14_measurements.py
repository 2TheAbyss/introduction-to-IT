n = int(input("Введите количество измерений n: "))
total = 0.0

for i in range(1, n + 1):
    value = float(input(f"Измерение {i}: "))
    total += value

if n > 0:
    average = total / n
    print(f"Сумма измерений: {total}")
    print(f"Среднее арифметическое: {average}")
else:
    print("Количество измерений должно быть больше 0")
