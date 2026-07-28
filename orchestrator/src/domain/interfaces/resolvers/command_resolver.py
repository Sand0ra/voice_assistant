from typing import Protocol

from domain.value_objects.command import Command


class ICommandResolver(Protocol):
    async def resolve(self, transcript: str) -> list[Command]: ...
