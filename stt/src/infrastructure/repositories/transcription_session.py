import asyncio

from domain.entities.transcription_session import TranscriptionSession
from domain.interfaces.repositories.transcription_session import (
    ITranscriptionSessionRepository,
)
from domain.value_objects.external_session_ref import ExternalSessionRef


class InMemoryTranscriptionSessionRepository(ITranscriptionSessionRepository):
    def __init__(self) -> None:
        self._sessions: dict[str, TranscriptionSession] = {}
        self._lock = asyncio.Lock()

    async def save(self, session: TranscriptionSession) -> None:
        async with self._lock:
            if session.external_ref:
                self._sessions[session.external_ref.ref_id] = session

    async def get_by_external_ref(
        self, session_red: ExternalSessionRef
    ) -> TranscriptionSession | None:
        async with self._lock:
            return self._sessions.get(session_red.ref_id)
