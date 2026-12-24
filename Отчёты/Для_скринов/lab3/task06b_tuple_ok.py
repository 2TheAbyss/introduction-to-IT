measurements = (1, 2, 3, 4, 5, 6, 7, 8)
x, y = measurements[:2]
print("Распакованы первые два:", x, y)
temp_list = list(measurements)
temp_list[2] = 999
updated_measurements = tuple(temp_list)
print("Исходный кортеж:", measurements)
print("Новый кортеж:", updated_measurements)
