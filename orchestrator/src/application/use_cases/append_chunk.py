from dataclasses import dataclass

from domain.interfaces.clients.stt import ISTTClient
from domain.value_objects.audio_chunk import AudioChunk
from domain.value_objects.external_session_ref import ExternalSessionRef


@dataclass
class AppendAudioChunkUseCase:
    stt: ISTTClient

    async def execute(
        self, external_ref: ExternalSessionRef, chunk: AudioChunk
    ) -> None:
        await self.stt.send_audio_chunk(external_session_id=external_ref.ref_id, chunk=chunk)
