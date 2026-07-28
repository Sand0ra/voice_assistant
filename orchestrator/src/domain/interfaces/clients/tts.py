from typing import Protocol


class ITTSClient(Protocol):
    async def speak(self, text: str) -> None: ...
