from dataclasses import dataclass

from domain.interfaces.audio_buffer import IAudioBuffer
from domain.interfaces.repositories.transcription_session import (
    ITranscriptionSessionRepository,
)
from domain.interfaces.stt_engine import ISTTEngine
from domain.value_objects.audio_chunk import AudioChunk
from domain.value_objects.external_session_ref import ExternalSessionRef


@dataclass
class AppendAudioChunkUseCase:
    repo: ITranscriptionSessionRepository
    stt_engine: ISTTEngine
    buffer: IAudioBuffer

    async def execute(
        self, external_ref: ExternalSessionRef, chunk: AudioChunk
    ) -> None:
        session = await self.repo.get_by_external_ref(ref=external_ref)
        session.register_chunk()

        result = await self.stt_engine.transcribe(
            session_id=session.id,
            audio=chunk.data,
            sample_rate=chunk.sample_rate,
        )

        if result.text:
            await self.buffer.append(session_id=session.id, result=result)

        await self.repo.save(session)
