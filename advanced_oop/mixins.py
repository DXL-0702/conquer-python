import json
from dataclasses import asdict, dataclass


class JsonMixin:
    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False)


class SlugMixin:
    def slug(self) -> str:
        title = getattr(self, "title", "")
        return "-".join(title.lower().split())


@dataclass
class Course(JsonMixin, SlugMixin):
    title: str
    teacher: str
    lessons: int


if __name__ == "__main__":
    course = Course("Python OOP", "Jaxson", 12)
    print(course.slug())
    print(course.to_json())
