measurements = [1, 3, 4, 6123, 44, 5, -4, 434, 34, 5, 5, 4, 2, 4, 5, 6, 4]

def calculate_average(measurements):
    total = 0
    for x in measurements:
        total += x
    return total / len(measurements)

def find_minimum(measurements):
    mn = measurements[0]
    for x in measurements:
        if x < mn:
            mn = x
    return mn

def find_maximum(measurements):
    mx = measurements[0]
    for x in measurements:
        if x > mx:
            mx = x
    return mx

def count_above_average(measurements):
    avg = calculate_average(measurements)
    count = 0
    for x in measurements:
        if x > avg:
            count += 1
    return count

def find_value(measurements, target):
    for i in range(len(measurements)):
        if measurements[i] == target:
            return i
    return -1

def analyze_measurements(measurements):
    return (find_minimum(measurements), find_maximum(measurements), calculate_average(measurements))

mn, mx, avg = analyze_measurements(measurements)
print("Количество измерений:", len(measurements))
print("Минимум:", mn)
print("Максимум:", mx)
print("Среднее значение:", avg)
print("Количество значений выше среднего:", count_above_average(measurements))
target = int(input("Введите значение для поиска: "))
idx = find_value(measurements, target)
if idx != -1:
    print(f"Значение {target} найдено на позиции (индекс): {idx}")
else:
    print(f"Значение {target} не найдено (-1)")
