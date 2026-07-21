from dataclasses import dataclass

from application.base.use_case import UseCase
from domain.interfaces.repositories.session import ISessionRepository


@dataclass
class AppendChunkUseCase(UseCase):
    session_repo: ISessionRepository

    async def execute(self, session_id: str, chunk_data: bytes) -> None:
        session = await self.session_repo.get(session_id)
        if session:
            session.add_chunk(chunk_data)
