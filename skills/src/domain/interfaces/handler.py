from typing import Protocol

from domain.value_objects.command import CommandResult


class ICommandHandler(Protocol):
    async def execute(self, parameters: dict[str, str]) -> CommandResult: ...
