"""Observer: notify subscribed views when expenses change."""

from typing import Protocol


class Observer(Protocol):
    def update(self, total: int) -> None: ...


class ExpenseTracker:
    def __init__(self):
        self.total = 0
        self.observers: list[Observer] = []

    def attach(self, observer: Observer) -> None:
        if observer not in self.observers:
            self.observers.append(observer)

    def detach(self, observer: Observer) -> None:
        self.observers.remove(observer)

    def notify(self) -> None:
        for observer in self.observers.copy():
            observer.update(self.total)

    def add_expense(self, amount: int) -> None:
        self.total += amount
        self.notify()


class TotalView:
    def update(self, total: int) -> None:
        print(f"Spent {total} AMD")


class BudgetView:
    def __init__(self, budget: int):
        self.budget = budget

    def update(self, total: int) -> None:
        print(f"Remaining {self.budget - total} AMD")


if __name__ == "__main__":
    tracker = ExpenseTracker()
    budget_view = BudgetView(5000)
    tracker.attach(TotalView())
    tracker.attach(budget_view)
    tracker.add_expense(1200)
    tracker.detach(budget_view)
    tracker.add_expense(300)  # Only TotalView receives this update.
