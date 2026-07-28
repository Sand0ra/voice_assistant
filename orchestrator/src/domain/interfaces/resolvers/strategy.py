from typing import Protocol
from domain.value_objects.command import Command


class ICommandResolverStrategy(Protocol):
    async def try_match(self, transcript: str) -> list[Command] | None:
        ...
