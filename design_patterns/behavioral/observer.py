from typing import Protocol


class Observer(Protocol):
    def update(self, event: str, payload: dict[str, object]) -> None:
        ...


class EventBus:
    def __init__(self) -> None:
        self._observers: list[Observer] = []

    def subscribe(self, observer: Observer) -> None:
        self._observers.append(observer)

    def publish(self, event: str, payload: dict[str, object]) -> None:
        for observer in self._observers:
            observer.update(event, payload)


class EmailNotifier:
    def update(self, event: str, payload: dict[str, object]) -> None:
        print(f"email: {event} -> {payload}")


class AuditLogger:
    def __init__(self) -> None:
        self.events: list[str] = []

    def update(self, event: str, payload: dict[str, object]) -> None:
        self.events.append(f"{event}:{payload}")


if __name__ == "__main__":
    bus = EventBus()
    logger = AuditLogger()
    bus.subscribe(EmailNotifier())
    bus.subscribe(logger)
    bus.publish("order.created", {"id": 1})
    print(logger.events)
