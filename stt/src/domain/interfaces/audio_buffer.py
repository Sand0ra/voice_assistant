from typing import Protocol
from uuid import UUID

from domain.value_objects.transcription_result import TranscriptionResult


class IAudioBuffer(Protocol):
    async def append(self, session_id: UUID, result: TranscriptionResult) -> None: ...

    async def get_all(self, session_id: UUID) -> list[TranscriptionResult]: ...

    async def pop_all(self, session_id: UUID) -> list[TranscriptionResult]: ...
