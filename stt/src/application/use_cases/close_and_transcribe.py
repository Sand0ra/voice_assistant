from dataclasses import dataclass

from domain.interfaces.audio_buffer import IAudioBuffer
from domain.interfaces.repositories.transcription_session import (
    ITranscriptionSessionRepository,
)
from domain.interfaces.stt_engine import ISTTEngine
from domain.value_objects.external_session_ref import ExternalSessionRef
from domain.value_objects.transcription_result import TranscriptionResult


@dataclass
class CloseAndTranscribeUseCase:
    repo: ITranscriptionSessionRepository
    buffer: IAudioBuffer
    engine: ISTTEngine

    async def execute(self, external_ref: ExternalSessionRef) -> TranscriptionResult:
        session = await self.repo.get_by_external_ref(ref=external_ref)
        session.close()

        raw_audio = await self.buffer.pop_all(session_id=session.id)

        await self.repo.save(session)

        # Костыль лютый 
        # Варианты в буффере хранить не TranscriptionResult а какой нибудь партишион обьект хранящий часть предложения
        text = ""
        language = raw_audio[0].language
        confidence = raw_audio[0].confidence

        for i in raw_audio:
            text += i.text
        return TranscriptionResult(text=text, language=language, confidence=confidence)
