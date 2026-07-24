from typing import Protocol

from domain.value_objects.command import Command, CommandResult


class ISkillsClient(Protocol):
    async def execute(self, command: Command) -> CommandResult: ...
