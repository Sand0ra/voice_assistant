from dataclasses import dataclass

from domain.interfaces.registry import ICommandHandlerRegistry
from domain.value_objects.command import Command, CommandResult


@dataclass
class ExecuteSkillCommandUseCase:
    registry: ICommandHandlerRegistry

    async def execute(self, command: Command) -> CommandResult:
        handler = await self.registry.get(command.intent)
        return await handler.execute(command.parameters)
