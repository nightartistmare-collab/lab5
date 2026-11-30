from models.vehicle import Vehicle


def main():
    vehicle1 = Vehicle("Toyota", "Camry", 2020)
    vehicle2 = Vehicle("Lada", "Vesta", 2022)

    print("Первый автомобиль:", vehicle1.brand, vehicle1.model, vehicle1.year, vehicle1._speed)
    print("Второй автомобиль:", vehicle2.brand, vehicle2.model, vehicle2.year, vehicle2._speed)

    vehicle1._speed = 60
    print("Скорость первого автомобиля после изменения:", vehicle1._speed)
    print("Скорость второго автомобиля:", vehicle2._speed)


if __name__ == "__main__":
    main()
