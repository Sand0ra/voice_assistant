from dataclasses import dataclass

import grpc
from application.use_cases.run_voice import RunVoiceSessionLoopUseCase
from infrastructure.audio.sounddevice_capture import SoundDeviceCapture
from infrastructure.clients.orchestrator import GrpcOrchestratorClient
from infrastructure.vad.silero_vad import SileroVAD
from infrastructure.wake_word.openwakeword_detector import OpenWakeWordDetector


@dataclass
class Settings:
    orchestrator_address: str = "localhost:50051"
    # wake_word_model_path: str = "infrastructure/wake_word/models/hey_assistant.onnx"
    wake_word_model_path: str = "hey_jarvis_v0.1"
    sample_rate: int = 16000
    channels: int = 1


class Container:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._channel: grpc.aio.Channel | None = None

    def _orchestrator_channel(self) -> grpc.aio.Channel:
        if self._channel is None:
            self._channel = grpc.aio.insecure_channel(
                self._settings.orchestrator_address
            )
        return self._channel

    def build_voice_session_loop(self) -> RunVoiceSessionLoopUseCase:
        return RunVoiceSessionLoopUseCase(
            capture=SoundDeviceCapture(
                self._settings.sample_rate, self._settings.channels
            ),
            detector=OpenWakeWordDetector(self._settings.wake_word_model_path),
            vad=SileroVAD(),
            orchestrator=GrpcOrchestratorClient(self._orchestrator_channel()),
        )

    async def shutdown(self) -> None:
        if self._channel is not None:
            await self._channel.close()
