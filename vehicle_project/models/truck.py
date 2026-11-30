from .vehicle import Vehicle


class Truck(Vehicle):
    def __init__(self, brand, model, year, max_load):
        super().__init__(brand, model, year)
        self.max_load = max_load

    def get_info(self):
        return f"{super().get_info()}, максимальная грузоподъёмность: {self.max_load} кг"

    def move(self):
        print(f"Грузовик {self.brand} {self.model} перевозит груз")
