from dataclasses import dataclass, field
from enum import Enum
from itertools import count


class TaskStatus(str, Enum):
    TODO = "todo"
    DOING = "doing"
    DONE = "done"


@dataclass
class Task:
    title: str
    status: TaskStatus = TaskStatus.TODO
    task_id: int = field(default=0)

    def start(self) -> None:
        if self.status is TaskStatus.DONE:
            raise ValueError("done task cannot be restarted")
        self.status = TaskStatus.DOING

    def finish(self) -> None:
        self.status = TaskStatus.DONE


class TaskManager:
    def __init__(self) -> None:
        self._ids = count(1)
        self._tasks: dict[int, Task] = {}

    def add(self, title: str) -> Task:
        task = Task(title=title, task_id=next(self._ids))
        self._tasks[task.task_id] = task
        return task

    def get(self, task_id: int) -> Task:
        return self._tasks[task_id]

    def list_by_status(self, status: TaskStatus) -> list[Task]:
        return [task for task in self._tasks.values() if task.status is status]


if __name__ == "__main__":
    manager = TaskManager()
    task = manager.add("write OOP examples")
    task.start()
    task.finish()
    print(manager.list_by_status(TaskStatus.DONE))
