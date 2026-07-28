from dataclasses import dataclass
from datetime import datetime

from domain.entities.dialog_session import DialogSession
from domain.interfaces.repositories.dialog_session import (
    IDialogSessionRepository,
)
from domain.value_objects.external_session_ref import ExternalSessionRef


@dataclass
class StartDialogSessionUseCase:
    repo: IDialogSessionRepository

    async def execute(self, external_ref: ExternalSessionRef) -> DialogSession:
        session = DialogSession(external_ref=external_ref, started_at=datetime.now())
        await self.repo.save(session)
        return session
