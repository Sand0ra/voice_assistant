from typing import AsyncIterable

from application.use_cases.append_chunk import AppendAudioChunkUseCase
from application.use_cases.proccessing_dialog import ProcessDialogSessionUseCase
from application.use_cases.start_dialog import StartDialogSessionUseCase
from domain.value_objects.audio_chunk import AudioChunk
from domain.value_objects.external_session_ref import ExternalSessionRef
from entrypoints.grpc.contracts import orchestrator_pb2, orchestrator_pb2_grpc
from grpc.aio import ServicingContext


class OrchestratorServicer(orchestrator_pb2_grpc.OrchestratorServicer):
    def __init__(
        self,
        start_dialog_uc: StartDialogSessionUseCase,
        append_chunk_uc: AppendAudioChunkUseCase,
        finalize_dialog_uc: ProcessDialogSessionUseCase,
    ):
        self._start_dialog_uc = start_dialog_uc
        self._append_chunk_uc = append_chunk_uc
        self._finalize_dialog_uc = finalize_dialog_uc

    async def NotifyWakeWord(
        self,
        request: orchestrator_pb2.WakeWordEvent,
        context: ServicingContext,
    ) -> orchestrator_pb2.Empty:
        external_ref = ExternalSessionRef(ref_id=request.session_id)

        await self._start_dialog_uc.execute(external_ref=external_ref)
        return orchestrator_pb2.Empty()

    async def StreamAudio(
        self,
        request_iterator: AsyncIterable[orchestrator_pb2.AudioChunkMessage],
        context: ServicingContext,
    ) -> orchestrator_pb2.Empty:
        session_ref: ExternalSessionRef | None = None

        async for chunk_msg in request_iterator:
            if session_ref is None:
                session_ref = ExternalSessionRef(ref_id=chunk_msg.session_id)

            chunk = AudioChunk(
                data=chunk_msg.data,
                sample_rate=chunk_msg.sample_rate,
                channels=chunk_msg.channels,
                sequence_number=chunk_msg.sequence_number,
            )

            await self._append_chunk_uc.execute(external_ref=session_ref, chunk=chunk)

        if session_ref:
            await self._finalize_dialog_uc.execute(external_ref=session_ref)

        return orchestrator_pb2.Empty()
