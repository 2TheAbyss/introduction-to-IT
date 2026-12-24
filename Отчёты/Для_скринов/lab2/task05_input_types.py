first_name = input("Введите имя: ")
last_name = input("Введите фамилию: ")
age_raw = input("Введите возраст: ")
print("Возраст без преобразования:", age_raw, "| тип:", type(age_raw))

age = int(age_raw)
height = float(input("Введите рост (в метрах): "))

print("\nВведённые данные:")
print(f"Пользователь: {first_name} {last_name}")
print("Возраст:", age, "| тип:", type(age))
print("Рост:", height, "| тип:", type(height))
