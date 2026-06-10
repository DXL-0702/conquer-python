from typing import Protocol


class Command(Protocol):
    def execute(self) -> None:
        ...

    def undo(self) -> None:
        ...


class TextBuffer:
    def __init__(self) -> None:
        self.text = ""


class InsertTextCommand:
    def __init__(self, buffer: TextBuffer, text: str) -> None:
        self.buffer = buffer
        self.text = text

    def execute(self) -> None:
        self.buffer.text += self.text

    def undo(self) -> None:
        self.buffer.text = self.buffer.text[: -len(self.text)]


class Editor:
    def __init__(self) -> None:
        self.history: list[Command] = []

    def run(self, command: Command) -> None:
        command.execute()
        self.history.append(command)

    def undo(self) -> None:
        if self.history:
            self.history.pop().undo()


if __name__ == "__main__":
    buffer = TextBuffer()
    editor = Editor()
    editor.run(InsertTextCommand(buffer, "Hello"))
    editor.run(InsertTextCommand(buffer, ", OOP"))
    print(buffer.text)
    editor.undo()
    print(buffer.text)
