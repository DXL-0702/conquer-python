class Product:
    def __init__(self, name: str, price: float) -> None:
        self.name = name
        self.price = price

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        if value < 0:
            raise ValueError("price cannot be negative")
        self._price = value

    @property
    def display_name(self) -> str:
        return self.name.title()


if __name__ == "__main__":
    product = Product("python handbook", 59)
    product.price = 49
    print(product.display_name, product.price)
