"""Chain of Responsibility: forward tickets until a team accepts them."""


class Handler:
    def __init__(self, next_handler=None):
        self.next_handler = next_handler

    def handle(self, topic: str) -> str:
        if self.next_handler:
            return self.next_handler.handle(topic)
        return "No matching team"


class BillingSupport(Handler):
    def handle(self, topic: str) -> str:
        if topic == "invoice":
            return "Billing team"
        return super().handle(topic)


class TechnicalSupport(Handler):
    def handle(self, topic: str) -> str:
        if topic == "connection":
            return "Technical team"
        return super().handle(topic)


if __name__ == "__main__":
    support = BillingSupport(TechnicalSupport())
    for ticket in ("invoice", "connection", "delivery"):
        print(f"{ticket} -> {support.handle(ticket)}")
