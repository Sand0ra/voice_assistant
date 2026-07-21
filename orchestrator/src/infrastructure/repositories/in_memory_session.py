import asyncio

from domain.entities.audio_session import AudioSession
from domain.interfaces.repositories.session import ISessionRepository


class InMemorySessionRepository(ISessionRepository):
    def __init__(self) -> None:
        self._sessions: dict[str, AudioSession] = {}
        self._lock = asyncio.Lock()

    async def set(self, session: AudioSession) -> None:
        async with self._lock:
            self._sessions[session.id] = session

    async def get(self, session_id: str) -> AudioSession | None:
        async with self._lock:
            return self._sessions.get(session_id)

    async def pop(self, session_id: str) -> AudioSession | None:
        async with self._lock:
            return self._sessions.pop(session_id, None)

    async def delete(self, session_id: str) -> None:
        async with self._lock:
            self._sessions.pop(session_id, None)
