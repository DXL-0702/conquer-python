class Settings:
    _instance: "Settings | None" = None

    def __new__(cls) -> "Settings":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.debug = False
            cls._instance.region = "local"
        return cls._instance


if __name__ == "__main__":
    a = Settings()
    b = Settings()
    a.debug = True
    print(a is b)
    print(b.debug)
