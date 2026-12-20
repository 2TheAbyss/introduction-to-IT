class Garage:
    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

    def remove_vehicle(self, vehicle):
        if vehicle in self.vehicles:
            self.vehicles.remove(vehicle)

    def show_all(self):
        if not self.vehicles:
            print("Гараж пуст.")
            return
        for vehicle in self.vehicles:
            print(vehicle.get_info())
            print(vehicle.move())

    def find_by_brand(self, brand):
        result = []
        for vehicle in self.vehicles:
            if vehicle.brand.lower() == brand.lower():
                result.append(vehicle)
        return result