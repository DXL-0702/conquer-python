class Student:
    school = "Noesis Academy"

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        self.scores: list[float] = []

    def add_score(self, score: float) -> None:
        if not 0 <= score <= 100:
            raise ValueError("score must be between 0 and 100")
        self.scores.append(score)

    def average(self) -> float:
        if not self.scores:
            return 0.0
        return sum(self.scores) / len(self.scores)

    def profile(self) -> str:
        return f"{self.name}({self.age}) from {self.school}, avg={self.average():.1f}"


if __name__ == "__main__":
    alice = Student("Alice", 18)
    alice.add_score(92)
    alice.add_score(88)
    print(alice.profile())
