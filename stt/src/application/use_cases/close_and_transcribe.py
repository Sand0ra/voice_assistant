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
        if not session:
            return TranscriptionResult(text="", language="ru", confidence=0.0)

        session.close()

        final_chunk = await self.engine.finalize_session(session_id=session.id)
        if final_chunk.text:
            await self.buffer.append(session_id=session.id, result=final_chunk)

        raw_audio = await self.buffer.pop_all(session_id=session.id)
        await self.repo.save(session)

        if not raw_audio:
            return TranscriptionResult(text="", language="ru", confidence=0.0)

        full_text = " ".join(item.text for item in raw_audio if item.text).strip()

        avg_confidence = sum(item.confidence for item in raw_audio) / len(raw_audio)

        return TranscriptionResult(
            text=full_text,
            language=raw_audio[0].language,
            confidence=avg_confidence,
        )
