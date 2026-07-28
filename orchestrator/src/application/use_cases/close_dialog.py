from dataclasses import dataclass

from domain.interfaces.clients.stt import ISTTClient
from domain.interfaces.repositories.dialog_session import IDialogSessionRepository
from domain.value_objects.external_session_ref import ExternalSessionRef
from domain.value_objects.transcription_result import TranscriptionResult


@dataclass
class CloseDialogSessionUseCase:
    repo: IDialogSessionRepository
    stt_client: ISTTClient

    async def execute(self, external_ref: ExternalSessionRef) -> TranscriptionResult:
        session = await self.repo.get_by_external_ref(ref=external_ref)

        session.mark_audio_finished()
        transcribe = await self.stt_client.close_and_transcribe(external_session_id=external_ref.ref_id)
        session.mark_transcribed(text=transcribe.text)
        await self.repo.save(session=session)
        return transcribe
