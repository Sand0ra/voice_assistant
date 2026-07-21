from dataclasses import dataclass

from application.base.use_case import RunnableUseCase
from domain.entities.audio_session import AudioCaptureSession
from domain.interfaces.audio_capture import IAudioCapture
from domain.interfaces.clients.orchestrator import IOrchestratorClient
from domain.interfaces.voice_activity_detector import IVoiceActivityDetector
from domain.interfaces.wake_word_detector import IWakeWordDetector

SILENCE_TIMEOUT_CHUNKS = 30


@dataclass
class RunVoiceSessionLoopUseCase(RunnableUseCase):
    capture: IAudioCapture
    detector: IWakeWordDetector
    vad: IVoiceActivityDetector
    orchestrator: IOrchestratorClient

    async def execute(self) -> None:
        session: AudioCaptureSession | None = None
        silence_run = 0

        async for chunk in self.capture.stream():
            if session is None:
                detection = self.detector.process(chunk)
                if detection is None:
                    continue

                session = AudioCaptureSession()
                session.trigger()
                await self.orchestrator.notify_wake_word(session, detection)
                session.start_streaming()
                silence_run = 0
                continue

            await self.orchestrator.send_audio_chunk(session, chunk)

            if self.vad.is_speech(chunk):
                silence_run = 0
            else:
                silence_run += 1
                if silence_run >= SILENCE_TIMEOUT_CHUNKS:
                    session.complete()
                    await self.orchestrator.close_session(session)
                    session = None
