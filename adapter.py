"""Adapter: use a legacy printer through the interface a client expects."""

from typing import Protocol


class Printer(Protocol):
    def print_text(self, text: str) -> None: ...


class LegacyPrinter:
    def print_document(self, lines: list[str]) -> None:
        for number, line in enumerate(lines, start=1):
            print(f"{number}. {line}")


class PrinterAdapter:
    def __init__(self, printer: LegacyPrinter):
        self.printer = printer

    def print_text(self, text: str) -> None:
        # The old printer needs a list of lines instead of a single string.
        self.printer.print_document(text.splitlines())


def print_schedule(printer: Printer) -> None:
    printer.print_text("09:00 Mathematics\n11:00 Programming")


if __name__ == "__main__":
    print_schedule(PrinterAdapter(LegacyPrinter()))
