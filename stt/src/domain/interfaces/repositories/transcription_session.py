from typing import Protocol
from domain.entities.transcription_session import TranscriptionSession
from domain.value_objects.external_session_ref import ExternalSessionRef


class ITranscriptionSessionRepository(Protocol):
    async def save(self, session: TranscriptionSession) -> None: ...
    async def get_by_external_ref(self, ref: ExternalSessionRef) -> TranscriptionSession: ...
