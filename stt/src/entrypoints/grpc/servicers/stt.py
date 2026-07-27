from typing import AsyncIterable
import grpc

from application.use_cases.append_chunk import AppendAudioChunkUseCase
from domain.value_objects.audio_chunk import AudioChunk
from domain.value_objects.external_session_ref import ExternalSessionRef
from entrypoints.grpc.contracts import stt_pb2, stt_pb2_grpc
from stt.src.application.use_cases.close_and_transcribe import CloseAndTranscribeUseCase
from stt.src.application.use_cases.open_session import OpenTranscriptionSessionUseCase


class STTServicer(stt_pb2_grpc.STTServiceServicer):
    def __init__(
        self,
        open_session_uc: OpenTranscriptionSessionUseCase,
        append_chunk_uc: AppendAudioChunkUseCase,
        close_uc: CloseAndTranscribeUseCase,
    ) -> None:
        self.open_session_uc = open_session_uc
        self.append_chunk_uc = append_chunk_uc
        self.close_uc = close_uc

    async def PushAudioStream(
        self,
        request_iterator: AsyncIterable[stt_pb2.AudioChunkMessage],
    ) -> stt_pb2.TranscribedMessage:
        session_ref: ExternalSessionRef | None = None

        async for chunk_msg in request_iterator:
            if session_ref is None:
                session_ref = ExternalSessionRef(ref_id=chunk_msg.session_id)
                await self.open_session_uc.execute(external_ref=session_ref)

            chunk = AudioChunk(
                data=chunk_msg.data,
                sample_rate=chunk_msg.sample_rate,
                channels=chunk_msg.channels,
                sequence_number=chunk_msg.sequence_number,
            )

            await self.append_chunk_uc.execute(
                external_ref=session_ref,
                chunk=chunk,
            )

        if session_ref is None:
            raise grpc.RpcError(
                grpc.StatusCode.INVALID_ARGUMENT, "No audio data provided"
            )

        result = await self.close_uc.execute(session_ref)

        return stt_pb2.TranscribedMessage(
            text=result.text, language=result.language, confidence=result.confidence
        )
