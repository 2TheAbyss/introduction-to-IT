from models.vehicle import Vehicle


class ElectricCar(Vehicle):
    def __init__(self, brand, model, year, battery_capacity, range_km):
        super().__init__(brand, model, year)
        self.battery_capacity = battery_capacity
        self.range_km = range_km

    def get_info(self):
        return (
            f"Электромобиль: {super().get_info()}, "
            f"батарея: {self.battery_capacity} кВт·ч, "
            f"запас хода: {self.range_km} км"
        )

    def move(self):
        return f"Электромобиль {self.brand} {self.model} бесшумно едет на электротяге."