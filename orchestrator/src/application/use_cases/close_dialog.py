from dataclasses import dataclass

from application.base.use_case import UseCase
from application.use_cases.resolve_command import ResolveCommandUseCase
from domain.interfaces.clients.stt import ISTTClient
from domain.interfaces.repositories.session import ISessionRepository


@dataclass
class CloseDialogUseCase(UseCase):
    session_repo: ISessionRepository
    stt_client: ISTTClient
    resolve_command_uc: ResolveCommandUseCase

    async def execute(self, session_id: str) -> None:
        session = await self.session_repo.get(session_id)
        if not session:
            return

        text = await self.stt_client.transcribe(session.get_full_audio())
        await self.resolve_command_uc.execute(text=text)
