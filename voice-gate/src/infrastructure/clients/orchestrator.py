import asyncio
from collections.abc import AsyncIterator

import grpc

from domain.entities.audio_session import AudioCaptureSession
from domain.interfaces.clients.orchestrator import IOrchestratorClient
from domain.value_objects.audio_chunk import AudioChunk
from domain.value_objects.wake_word_detection import WakeWordDetection
from infrastructure.grpc.protobufs import orchestrator_pb2, orchestrator_pb2_grpc

_SENTINEL = object()


class GrpcOrchestratorClient(IOrchestratorClient):
    def __init__(self, channel: grpc.aio.Channel) -> None:
        self._stub = orchestrator_pb2_grpc.OrchestratorStub(channel)
        self._queues: dict[str, asyncio.Queue] = {}
        self._stream_tasks: dict[str, asyncio.Task] = {}

    async def notify_wake_word(self, session: AudioCaptureSession, detection: WakeWordDetection) -> None:
        await self._stub.NotifyWakeWord(
            orchestrator_pb2.WakeWordEvent(  # type: ignore
                session_id=str(session.id),
                keyword=detection.keyword,
                confidence=detection.confidence,
            )
        )

    async def send_audio_chunk(self, session: AudioCaptureSession, chunk: AudioChunk) -> None:
        session_id = str(session.id)
        if session_id not in self._queues:
            self._start_stream(session_id)
        await self._queues[session_id].put(chunk)

    async def close_session(self, session: AudioCaptureSession) -> None:
        session_id = str(session.id)
        queue = self._queues.pop(session_id, None)
        if queue is None:
            return
        await queue.put(_SENTINEL)
        task = self._stream_tasks.pop(session_id)
        await task

    def _start_stream(self, session_id: str) -> None:
        queue: asyncio.Queue = asyncio.Queue()
        self._queues[session_id] = queue

        async def request_iterator() -> AsyncIterator[
            orchestrator_pb2.AudioChunkMessage  # type: ignore
        ]:
            while True:
                item = await queue.get()
                if item is _SENTINEL:
                    return
                yield orchestrator_pb2.AudioChunkMessage(  # type: ignore
                    session_id=session_id,
                    data=item.data,
                    sample_rate=item.sample_rate,
                    channels=item.channels,
                    sequence_number=item.sequence_number,
                )

        self._stream_tasks[session_id] = asyncio.create_task(
            self._stub.StreamAudio(request_iterator())
        )
