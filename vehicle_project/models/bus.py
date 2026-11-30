from .vehicle import Vehicle


class Bus(Vehicle):
    def __init__(self, brand, model, year, capacity, route_number):
        super().__init__(brand, model, year)
        self.capacity = capacity
        self.route_number = route_number

    def get_info(self):
        return (
            f"{super().get_info()}, вместимость: {self.capacity} пассажиров, "
            f"маршрут: {self.route_number}"
        )

    def move(self):
        print(f"Автобус {self.brand} {self.model} едет по маршруту {self.route_number}")
