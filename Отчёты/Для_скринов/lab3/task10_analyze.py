measurements = (1, 2, 3, 4, 5, 6, 7, 8)

def analyze(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

result = analyze(measurements)
print("Кортеж:", result)
mn, mx, avg = result
print(f"Распаковано: min={mn}, max={mx}, avg={avg}")
