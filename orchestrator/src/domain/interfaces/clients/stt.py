from typing import Protocol

from domain.value_objects.audio_chunk import AudioChunk
from domain.value_objects.transcription_result import TranscriptionResult


class ISTTClient(Protocol):
    async def send_audio_chunk(self, external_session_id: str, chunk: AudioChunk) -> None:
        """session_id из voice-gate End-to-End сквозной ID"""
        ...

    async def close_and_transcribe(self, external_session_id: str) -> TranscriptionResult: ...
