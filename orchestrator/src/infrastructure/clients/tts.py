from domain.interfaces.clients.tts import ITTSClient


class GrpcTTSClient(ITTSClient):
    async def speak(self, text: str) -> None: ...
