from uuid import UUID
from domain.interfaces.audio_buffer import IAudioBuffer
from domain.value_objects.transcription_result import TranscriptionResult


class InMemoryAudioBuffer(IAudioBuffer):
    def __init__(self) -> None:
        self._storage: dict[UUID, list[TranscriptionResult]] = {}

    async def append(self, session_id: UUID, result: TranscriptionResult) -> None:
        if session_id not in self._storage:
            self._storage[session_id] = []
        self._storage[session_id].append(result)

    async def get_all(self, session_id: UUID) -> list[TranscriptionResult]:
        return self._storage.get(session_id, [])

    async def pop_all(self, session_id: UUID) -> list[TranscriptionResult]:
        return self._storage.pop(session_id, [])
