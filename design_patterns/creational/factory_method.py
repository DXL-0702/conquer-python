from abc import ABC, abstractmethod


class Parser(ABC):
    @abstractmethod
    def parse(self, text: str) -> dict[str, str]:
        raise NotImplementedError


class JsonLikeParser(Parser):
    def parse(self, text: str) -> dict[str, str]:
        pairs = [part.split(":") for part in text.split(",")]
        return {key.strip(): value.strip() for key, value in pairs}


class QueryStringParser(Parser):
    def parse(self, text: str) -> dict[str, str]:
        pairs = [part.split("=") for part in text.split("&")]
        return {key.strip(): value.strip() for key, value in pairs}


def create_parser(format_name: str) -> Parser:
    if format_name == "json-like":
        return JsonLikeParser()
    if format_name == "query-string":
        return QueryStringParser()
    raise ValueError(f"unsupported parser: {format_name}")


if __name__ == "__main__":
    parser = create_parser("query-string")
    print(parser.parse("name=Alice&role=admin"))
