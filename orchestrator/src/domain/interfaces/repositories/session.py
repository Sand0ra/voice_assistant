from typing import Protocol

from domain.entities.audio_session import AudioSession


class ISessionRepository(Protocol):
    async def set(self, session: AudioSession) -> None:
        pass

    async def get(self, session_id: str) -> AudioSession | None:
        pass

    async def pop(self, session_id: str) -> AudioSession | None:
        pass

    async def delete(self, session_id: str) -> None:
        pass
