measurements = (1, 2, 3, 4, 5, 6, 7, 8)

def calculate_sum(numbers):
    total = 0
    for n in numbers:
        total += n
    return total

def find_min(numbers):
    mn = numbers[0]
    for n in numbers:
        if n < mn:
            mn = n
    return mn

def find_max(numbers):
    mx = numbers[0]
    for n in numbers:
        if n > mx:
            mx = n
    return mx

print("Собственные:", calculate_sum(measurements), find_min(measurements), find_max(measurements))
print("Встроенные: ", sum(measurements), min(measurements), max(measurements))
