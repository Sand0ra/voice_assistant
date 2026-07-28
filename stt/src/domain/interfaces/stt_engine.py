from typing import Protocol
from uuid import UUID
from domain.value_objects.transcription_result import TranscriptionResult


class ISTTEngine(Protocol):
    async def transcribe(
        self, session_id: UUID, audio: bytes, sample_rate: int
    ) -> TranscriptionResult: ...

    async def finalize_session(self, session_id: UUID) -> TranscriptionResult: ...
