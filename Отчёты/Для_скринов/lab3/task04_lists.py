numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
print("Первый, третий, последний:", numbers[0], numbers[2], numbers[-1])
numbers[1] = 777
numbers.append(999)
removed = numbers.pop(0)
print("Удалён элемент:", removed)
print("Итоговый список:", numbers)
print("Количество элементов:", len(numbers))
