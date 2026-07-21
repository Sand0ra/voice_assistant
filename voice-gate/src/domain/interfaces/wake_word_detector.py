from typing import Protocol

from domain.value_objects.audio_chunk import AudioChunk
from domain.value_objects.wake_word_detection import WakeWordDetection


class IWakeWordDetector(Protocol):
    def process(self, chunk: AudioChunk) -> WakeWordDetection | None:
        """Возвращает детект, если чанк содержит wake word, иначе None."""
