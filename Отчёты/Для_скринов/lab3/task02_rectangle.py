def calculate_rectangle(width, height):
    return width * height

def calculate_perimeter(width, height):
    return 2 * (width + height)

def describe_rectangle(width, height, unit="см"):
    print(f"width={width} {unit}, height={height} {unit}")

print("Площадь:", calculate_rectangle(10, 10))
print("Периметр:", calculate_perimeter(5, 5))
describe_rectangle(3, 4, "м")
describe_rectangle(1, 2)
