import grpc

from application.use_cases.run_voice import RunVoiceSessionLoopUseCase
from core.settings.setup import Settings
from infrastructure.audio.sounddevice_capture import SoundDeviceCapture
from infrastructure.clients.orchestrator import GrpcOrchestratorClient
from infrastructure.vad.silero_vad import SileroVAD
from infrastructure.wake_word.openwakeword_detector import OpenWakeWordDetector


class Container:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._channel: grpc.aio.Channel | None = None

    def _orchestrator_channel(self) -> grpc.aio.Channel:
        if self._channel is None:
            self._channel = grpc.aio.insecure_channel(self._settings.orchestrator.address)
        return self._channel

    def build_voice_session_loop(self) -> RunVoiceSessionLoopUseCase:
        return RunVoiceSessionLoopUseCase(
            capture=SoundDeviceCapture(
                self._settings.audio.sample_rate, self._settings.audio.channels
            ),
            detector=OpenWakeWordDetector(self._settings.orchestrator.wake_word_model_path),
            vad=SileroVAD(),
            orchestrator=GrpcOrchestratorClient(self._orchestrator_channel()),
        )

    async def shutdown(self) -> None:
        if self._channel is not None:
            await self._channel.close()
