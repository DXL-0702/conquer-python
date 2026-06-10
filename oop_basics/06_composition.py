class Engine:
    def __init__(self, horsepower: int) -> None:
        self.horsepower = horsepower
        self.running = False

    def start(self) -> None:
        self.running = True


class Gps:
    def route_to(self, destination: str) -> str:
        return f"route calculated to {destination}"


class Car:
    def __init__(self, brand: str, engine: Engine, gps: Gps) -> None:
        self.brand = brand
        self.engine = engine
        self.gps = gps

    def drive_to(self, destination: str) -> str:
        self.engine.start()
        route = self.gps.route_to(destination)
        return f"{self.brand} is driving: {route}"


if __name__ == "__main__":
    car = Car("Aster", Engine(250), Gps())
    print(car.drive_to("Hangzhou"))
