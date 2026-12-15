"""Command: a button executes a lamp command and can undo it."""

from typing import Protocol


class Lamp:
    def __init__(self):
        self.is_on = False

    def set_power(self, on: bool) -> None:
        self.is_on = on
        print("Lamp on" if on else "Lamp off")


class Command(Protocol):
    def execute(self) -> None: ...
    def undo(self) -> None: ...


class TurnOnCommand:
    def __init__(self, lamp: Lamp):
        self.lamp = lamp
        self.history: list[bool] = []

    def execute(self) -> None:
        self.history.append(self.lamp.is_on)
        self.lamp.set_power(True)

    def undo(self) -> None:
        if self.history:
            self.lamp.set_power(self.history.pop())


class Button:
    def __init__(self, command: Command):
        self.command = command

    def press(self) -> None:
        self.command.execute()

    def undo(self) -> None:
        self.command.undo()


if __name__ == "__main__":
    lamp = Lamp()
    button = Button(TurnOnCommand(lamp))
    button.press()
    button.undo()
