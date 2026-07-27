from typing import Mapping
from domain.enums import IntentType
from domain.interfaces.handler import ICommandHandler
from domain.interfaces.registry import ICommandHandlerRegistry

class DictCommandHandlerRegistry(ICommandHandlerRegistry):
    def __init__(self, handlers: Mapping[IntentType, ICommandHandler]) -> None:
        self._handlers = dict(handlers)

    async def get(self, intent: IntentType) -> ICommandHandler:
        handler = self._handlers.get(intent)
        if not handler:
            raise KeyError(f"No command handler registered for intent: {intent}")
        return handler
