from dataclasses import dataclass

from domain.entities.transcription_session import TranscriptionSession
from domain.interfaces.repositories.transcription_session import ITranscriptionSessionRepository
from domain.value_objects.external_session_ref import ExternalSessionRef


@dataclass
class OpenTranscriptionSessionUseCase:
    repo: ITranscriptionSessionRepository

    async def execute(self, external_ref: ExternalSessionRef) -> TranscriptionSession:
        session = TranscriptionSession(external_ref=external_ref)
        await self.repo.save(session)
        return session
