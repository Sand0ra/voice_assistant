from collections.abc import AsyncIterator
from typing import Protocol

from domain.value_objects.audio_chunk import AudioChunk


class IAudioCapture(Protocol):
    def stream(self) -> AsyncIterator[AudioChunk]:
        """Бесконечный поток чанков с микрофона, пока сервис жив."""
        ...
