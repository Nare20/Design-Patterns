"""Decorator: add ingredients while keeping the Coffee interface."""

from typing import Protocol


class Coffee(Protocol):
    def cost(self) -> int: ...


class SimpleCoffee:
    def cost(self) -> int:
        return 500


class CoffeeDecorator:
    def __init__(self, coffee: Coffee):
        self.coffee = coffee

    def cost(self) -> int:
        return self.coffee.cost()


class Milk(CoffeeDecorator):
    def cost(self) -> int:
        return super().cost() + 100


class Chocolate(CoffeeDecorator):
    def cost(self) -> int:
        return super().cost() + 150


if __name__ == "__main__":
    plain = SimpleCoffee()
    latte = Milk(plain)
    mocha = Chocolate(latte)
    print(f"Coffee = {plain.cost()} AMD")
    print(f"Coffee + milk = {latte.cost()} AMD")
    print(f"Coffee + milk + chocolate = {mocha.cost()} AMD")
