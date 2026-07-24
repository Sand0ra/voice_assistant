from typing import Protocol

from domain.enums import IntentType
from domain.interfaces.handler import ICommandHandler


class ICommandHandlerRegistry(Protocol):
    async def get(self, intent: IntentType) -> ICommandHandler: ...
