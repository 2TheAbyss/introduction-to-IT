measurements = (1, 2, 3, 4, 5, 6, 7, 8)

def find_element(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i
    return -1

print("Индекс числа 4:", find_element(measurements, 4))
print("Индекс числа 1109:", find_element(measurements, 1109))
