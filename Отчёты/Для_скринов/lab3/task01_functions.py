def greet(name):
    print(f"Привет, {name}")

def square(number):
    return number ** 2

def max_of_two(a, b):
    return a if a > b else b

greet("Саша")
greet("Костя")
print("square(4) =", square(4))
print("square(5) =", square(5))
print("max_of_two(3, 5) =", max_of_two(3, 5))
print("max_of_two(9, 1) =", max_of_two(9, 1))
