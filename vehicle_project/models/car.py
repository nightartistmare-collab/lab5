from .vehicle import Vehicle


class Car(Vehicle):
    def __init__(self, brand, model, year, doors):
        super().__init__(brand, model, year)
        self.doors = doors

    def get_info(self):
        return f"{super().get_info()}, количество дверей: {self.doors}"

    def move(self):
        print(f"Автомобиль {self.brand} {self.model} едет по дороге")
