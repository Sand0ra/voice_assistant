from functools import cached_property

from entrypoints.grpc.settings import Settings
from application.use_cases.append_chunk import AppendAudioChunkUseCase
from application.use_cases.close_and_transcribe import CloseAndTranscribeUseCase
from application.use_cases.open_session import OpenTranscriptionSessionUseCase
from entrypoints.grpc.servicers.stt import STTServicer
from infrastructure.in_memory_buffer import InMemoryAudioBuffer
from infrastructure.repositories.transcription_session import (
    InMemoryTranscriptionSessionRepository,
)
from infrastructure.vosk_engine import VoskRecognizeEngine


class Container:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    @cached_property
    def stt_engine(self) -> VoskRecognizeEngine:
        return VoskRecognizeEngine(model_path=self.settings.vosk_engine.vosk_model_path)

    @cached_property
    def session_repo(self) -> InMemoryTranscriptionSessionRepository:
        return InMemoryTranscriptionSessionRepository()

    @cached_property
    def audio_buffer(self) -> InMemoryAudioBuffer:
        return InMemoryAudioBuffer()

    @property
    def open_session_uc(self) -> OpenTranscriptionSessionUseCase:
        return OpenTranscriptionSessionUseCase(repo=self.session_repo)

    @property
    def append_chunk_uc(self) -> AppendAudioChunkUseCase:
        return AppendAudioChunkUseCase(
            repo=self.session_repo,
            stt_engine=self.stt_engine,
            buffer=self.audio_buffer,
        )

    @property
    def close_transcribe_uc(self) -> CloseAndTranscribeUseCase:
        return CloseAndTranscribeUseCase(
            repo=self.session_repo,
            buffer=self.audio_buffer,
            engine=self.stt_engine,
        )

    @property
    def stt_servicer(self) -> STTServicer:
        return STTServicer(
            open_session_uc=self.open_session_uc,
            append_chunk_uc=self.append_chunk_uc,
            close_uc=self.close_transcribe_uc,
        )
