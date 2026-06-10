class Temperature:
    unit = "C"

    def __init__(self, celsius: float) -> None:
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, fahrenheit: float) -> "Temperature":
        return cls((fahrenheit - 32) * 5 / 9)

    @staticmethod
    def is_freezing(celsius: float) -> bool:
        return celsius <= 0

    def format(self) -> str:
        return f"{self.celsius:.1f} {self.unit}"


if __name__ == "__main__":
    temp = Temperature.from_fahrenheit(86)
    print(temp.format())
    print(Temperature.is_freezing(-1))
