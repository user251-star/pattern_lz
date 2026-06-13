from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Any

class Observer(ABC):
    @abstractmethod
    def update(self, event: str, data: Any) -> None:
        pass


class Subject(ABC):
    def __init__(self) -> None:
        self.observers: set[Observer] = set()

    def attach(self, obs: Observer) -> None:
        self.observers.add(obs)

    def detach(self, obs: Observer) -> None:
        self.observers.discard(obs)

    def notify(self, event: str, data: Any) -> None:
        for obs in list(self.observers):
            obs.update(event, data)