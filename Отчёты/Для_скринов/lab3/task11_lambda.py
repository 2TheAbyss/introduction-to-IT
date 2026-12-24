numbers = [-10, 3, -2, 8, -5]
print("Обычная сортировка:", sorted(numbers))
print("По модулю (lambda):", sorted(numbers, key=lambda x: abs(x)))
print("Исходный список:", numbers)
