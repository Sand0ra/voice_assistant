from dataclasses import dataclass

from application.base.use_case import UseCase
from domain.entities.audio_session import AudioSession
from domain.interfaces.repositories.session import ISessionRepository


@dataclass
class StartDialogUseCase(UseCase):
    session_repo: ISessionRepository

    async def execute(self, session_id: str, keyword: str, confidence: float) -> None:
        session = AudioSession(id=session_id, keyword=keyword)
        await self.session_repo.set(session)
