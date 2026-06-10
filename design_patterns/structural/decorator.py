from typing import Protocol


class DataSource(Protocol):
    def read(self) -> str:
        ...


class TextSource:
    def __init__(self, text: str) -> None:
        self.text = text

    def read(self) -> str:
        return self.text


class UpperCaseDecorator:
    def __init__(self, source: DataSource) -> None:
        self.source = source

    def read(self) -> str:
        return self.source.read().upper()


class PrefixDecorator:
    def __init__(self, source: DataSource, prefix: str) -> None:
        self.source = source
        self.prefix = prefix

    def read(self) -> str:
        return self.prefix + self.source.read()


if __name__ == "__main__":
    source = PrefixDecorator(UpperCaseDecorator(TextSource("hello")), "LOG: ")
    print(source.read())
