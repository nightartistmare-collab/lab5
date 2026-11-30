from garage import Garage
from models.bus import Bus
from models.car import Car
from models.motorcycle import Motorcycle
from models.truck import Truck
from models.vehicle import Vehicle


def main():
    try:
        Vehicle("Toyota", "Camry", 2020)
    except TypeError as error:
        print("Нельзя создать объект Vehicle:", error)
        print("Vehicle содержит абстрактный метод move(), который должны реализовать наследники.")

    vehicle1 = Car("Toyota", "Camry", 2020, 4)
    vehicle2 = Car("Lada", "Vesta", 2022, 4)

    print("Первый автомобиль:", vehicle1.brand, vehicle1.model, vehicle1.year, vehicle1.speed)
    print("Второй автомобиль:", vehicle2.brand, vehicle2.model, vehicle2.year, vehicle2.speed)

    vehicle1.accelerate(60)
    print("Скорость первого автомобиля после изменения:", vehicle1.speed)
    print("Скорость второго автомобиля:", vehicle2.speed)

    print("После разгона:", vehicle1.get_info())
    vehicle1.brake(20)
    print("После торможения:", vehicle1.get_info())
    vehicle1.brake(100)
    print("После сильного торможения:", vehicle1.get_info())
    vehicle1.accelerate(30)
    vehicle1.stop()
    print("После остановки:", vehicle1.get_info())

    vehicle1.speed = 50
    print("После присваивания speed:", vehicle1.get_info())
    try:
        vehicle1.speed = -10
    except ValueError as error:
        print("Ошибка:", error)
    print("Скорость после попытки присвоить отрицательное значение:", vehicle1.speed)

    print(vehicle1)
    print(vehicle2)

    car = Car("Hyundai", "Solaris", 2021, 4)
    print("Автомобиль:", car.get_info())
    car.accelerate(80)
    print("После разгона:", car.get_info())
    car.brake(30)
    print("После торможения:", car.get_info())
    car.stop()
    print("После остановки:", car.get_info())

    vehicles = [
        car,
        Truck("КамАЗ", "5490", 2023, 10000),
        Motorcycle("Урал", "Турист", 2022, True),
        Bus("ЛиАЗ", "5292", 2024, 100, "т54"),
    ]

    for vehicle in vehicles:
        vehicle.move()
        print(vehicle.get_info())

    garage = Garage()
    for vehicle in vehicles:
        garage.add_vehicle(vehicle)

    print("Все транспортные средства в гараже:")
    garage.show_all()

    print("Поиск по марке КамАЗ:")
    for vehicle in garage.find_by_brand("КамАЗ"):
        print(vehicle)

    garage.remove_vehicle(car)
    print("Гараж после удаления автомобиля:")
    garage.show_all()


if __name__ == "__main__":
    main()
