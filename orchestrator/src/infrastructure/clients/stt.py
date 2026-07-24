from typing import Dict

import grpc
from domain.interfaces.clients.stt import ISTTClient
from domain.value_objects.audio_chunk import AudioChunk
from domain.value_objects.transcription_result import TranscriptionResult

from infrastructure.clients.contracts import stt_pb2, stt_pb2_grpc


class GrpcSTTClient(ISTTClient):
    def __init__(self, channel: grpc.aio.Channel):
        self._stub = stt_pb2_grpc.STTServiceStub(channel)
        self._active_streams: Dict[str, grpc.aio.ClientStreamingCall] = {}

    async def send_audio_chunk(self, session_id: str, chunk: AudioChunk) -> None:
        if session_id not in self._active_streams:
            self._active_streams[session_id] = self._stub.PushAudioStream()

        call = self._active_streams[session_id]

        message = stt_pb2.AudioChunkMessage(
            session_id=session_id,
            data=chunk.data,
            sample_rate=chunk.sample_rate,
            channels=chunk.channels,
            sequence_number=chunk.sequence_number,
        )

        await call.write(message)

    async def close_and_transcribe(self, session_id: str) -> TranscriptionResult:
        call = self._active_streams.pop(session_id, None)

        if not call:
            raise ValueError(f"Active STT stream for session {session_id} not found.")

        await call.done_writing()

        response: stt_pb2.TranscribedMessage = await call

        return TranscriptionResult(
            text=response.text,
            language=response.language,
            confidence=response.confidence,
        )
