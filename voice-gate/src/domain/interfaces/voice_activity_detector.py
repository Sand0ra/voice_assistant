from typing import Protocol

from domain.value_objects.audio_chunk import AudioChunk


class IVoiceActivityDetector(Protocol):
    def is_speech(self, chunk: AudioChunk) -> bool: ...
