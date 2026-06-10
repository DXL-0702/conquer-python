from dataclasses import dataclass, field
from datetime import datetime


@dataclass(order=True, frozen=True)
class Version:
    major: int
    minor: int
    patch: int = 0


@dataclass
class Article:
    title: str
    author: str
    tags: list[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)

    def add_tag(self, tag: str) -> None:
        if tag not in self.tags:
            self.tags.append(tag)


if __name__ == "__main__":
    article = Article("OOP in Python", "Jaxson")
    article.add_tag("python")
    article.add_tag("oop")
    print(article)
    print(Version(1, 2) < Version(1, 3))
