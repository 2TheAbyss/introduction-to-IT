# def calc(a):
#     s = 0
#     for x in a:
#         s = s + x
#     return s / len(a)


# def mx(a):
#     m = a[0]
#     for x in a:
#         m = max(m, x)
#     return m


# def countpos(a):
#     c = 0
#     for x in a:
#         if x > 0:
#             c = c + 1
#     return c


def calculate_average(numbers):
    if not numbers:
        raise ValueError("Список чисел не должен быть пустым")
    total = 0
    for number in numbers:
        total += number
    return total / len(numbers)


def find_max(numbers):
    current_max = numbers[0]
    for number in numbers:
        current_max = max(current_max, number)
    return current_max


def count_positive(numbers):
    count = 0
    for number in numbers:
        if number > 0:
            count += 1
    return count


def analyze_numbers(numbers):
    if not numbers:
        raise ValueError("Список чисел не должен быть пустым")

    total = 0
    min_value = numbers[0]
    max_value = numbers[0]

    for number in numbers:
        total += number
        max_value = max(max_value, number)
        min_value = min(min_value, number)

    average = total / len(numbers)
    return min_value, max_value, average
