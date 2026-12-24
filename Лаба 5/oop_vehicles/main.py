from models.vehicle import Vehicle
from models.car import Car #6
from models.motorcycle import Motorcycle #8
from models.truck import Truck #8
from garage import Garage
# car1 = Vehicle("Toyota", "Camry", 2024)
# car2 = Vehicle("Lada", "Vesta", 2021)

# print(car1.brand, car1.model, car1.year, car1._speed)
# print(car2.brand, car2.model, car2.year, car2._speed)

# # Проверяем, что состояние у объектов независимое:
# car1._speed = 50
# print("После разгона первой машины:")
# print("car1 speed:", car1._speed)
# print("car2 speed:", car2._speed)


# car1.stop()
# car1.accelerate(60)
# print(car1.get_info()) 

# car1.brake(10)
# print(car1.get_info())

# car1.brake(100000000000000)
# print(car1.get_info())

# car1.accelerate(220)
# print(car1.get_info())
# car1.stop()
# print(car1.get_info())

# # тест для 5


# car = Vehicle("Toyota", "Camry", 2024)

# car.speed = 80
# print("Задали:", car.speed)

# car.accelerate(20)
# print("Разогнались:", car.speed)

# car.brake(150)
# print("Затормозили:", car)

# try:
#     car.speed = -10
# except ValueError as e:
#     print("Защита сработала:", e)

# # для проверки 6

# car = Car("Toyota", "Camry", 2024, doors=4)

# car.stop()
# car.accelerate(60)
# car.brake(20)
# print("Скорость:", car.speed)

# print(car.get_info())

# car.stop()
# print("После остановки:", car.get_info())
# # 7
# from models.motorcycle import Motorcycle
# from models.truck import Truck

# truck = Truck("КАМАЗ", "5490", 2022, max_load=20)
# truck.accelerate(50)
# print(truck.get_info())

# motorcycle = Motorcycle("Yamaha", "MT-07", 2023, has_sidecar=False)
# motorcycle.accelerate(90)
# print(motorcycle.get_info())    
# Задание 8,
# try:
#     v = Vehicle("Test", "Model", 2020)
# except TypeError as e:
#     print("Ошибка создания Vehicle:", e)
# # 9
# car = Car("Toyota", "Camry", 2024, doors=4)
# car.accelerate(60)

# truck = Truck("КАМАЗ", "5490", 2022, max_load=20)
# truck.accelerate(50)

# motorcycle = Motorcycle("Yamaha", "MT-07", 2023, has_sidecar=False)
# motorcycle.accelerate(90)

# vehicles = [car, truck, motorcycle]

# for vehicle in vehicles:
#     print(vehicle.get_info())
#     print(vehicle.move())
#     print()

# Final

from garage import Garage
from models.car import Car
from models.electric_car import ElectricCar
from models.motorcycle import Motorcycle
from models.truck import Truck


def main():
    garage = Garage()

    car = Car("Toyota", "Camry", 2024, doors=4)
    car.accelerate(60)

    truck = Truck("КАМАЗ", "5490", 2022, max_load=20)
    truck.accelerate(50)

    motorcycle = Motorcycle("Yamaha", "MT-07", 2023, has_sidecar=False)
    motorcycle.accelerate(90)

    xiaomi = ElectricCar(
        "Xiaomi", "SU7 Max", 2024, battery_capacity=101, range_km=800
    )
    xiaomi.accelerate(100)

    garage.add_vehicle(car)
    garage.add_vehicle(truck)
    garage.add_vehicle(motorcycle)
    garage.add_vehicle(xiaomi)

    print("=== Весь транспорт в гараже ===")
    garage.show_all()

    print("\n=== Поиск по марке Xiaomi ===")
    for vehicle in garage.find_by_brand("Xiaomi"):
        print(f"результаты поиска{vehicle.get_info()}")

    print("\n=== Общий список vehicles (полиморфизм) ===")
    vehicles = [car, truck, motorcycle, xiaomi]
    for vehicle in vehicles:
        print(vehicle.get_info())
        print(vehicle.move())

    print("\n=== После удаления мотоцикла ===")
    garage.remove_vehicle(motorcycle)
    garage.show_all()


if __name__ == "__main__":
    main()