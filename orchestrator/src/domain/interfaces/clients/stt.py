from typing import Protocol


class ISTTClient(Protocol):
    
    async def transcribe(self, audio: bytes):
        ...
