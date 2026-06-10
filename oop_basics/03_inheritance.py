class Employee:
    def __init__(self, name: str, base_salary: float) -> None:
        self.name = name
        self.base_salary = base_salary

    def monthly_pay(self) -> float:
        return self.base_salary


class Engineer(Employee):
    def __init__(self, name: str, base_salary: float, skill_bonus: float) -> None:
        super().__init__(name, base_salary)
        self.skill_bonus = skill_bonus

    def monthly_pay(self) -> float:
        return self.base_salary + self.skill_bonus


class Sales(Employee):
    def __init__(self, name: str, base_salary: float, commission: float) -> None:
        super().__init__(name, base_salary)
        self.commission = commission

    def monthly_pay(self) -> float:
        return self.base_salary + self.commission


if __name__ == "__main__":
    team = [Engineer("Grace", 20000, 3000), Sales("Lin", 12000, 8000)]
    for member in team:
        print(member.name, member.monthly_pay())
