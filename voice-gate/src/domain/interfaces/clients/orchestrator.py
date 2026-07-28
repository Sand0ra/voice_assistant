from typing import Protocol

from domain.entities.audio_session import AudioCaptureSession
from domain.value_objects.audio_chunk import AudioChunk
from domain.value_objects.wake_word_detection import WakeWordDetection


class IOrchestratorClient(Protocol):
    async def notify_wake_word(
        self, session: AudioCaptureSession, detection: WakeWordDetection
    ) -> None: ...

    async def send_audio_chunk(self, session: AudioCaptureSession, chunk: AudioChunk) -> None: ...

    async def close_session(self, session: AudioCaptureSession) -> None: ...
