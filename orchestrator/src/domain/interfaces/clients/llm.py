from typing import Protocol


class ILLMClient(Protocol):
    async def resolve_intents(self, transcript: str): ...
