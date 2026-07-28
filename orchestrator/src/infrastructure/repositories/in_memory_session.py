import asyncio

from domain.entities.dialog_session import DialogSession
from domain.interfaces.repositories.dialog_session import IDialogSessionRepository
from domain.value_objects.external_session_ref import ExternalSessionRef


class InMemoryDialogSessionRepository(IDialogSessionRepository):
    def __init__(self) -> None:
        self._sessions: dict[str, DialogSession] = {}
        self._lock = asyncio.Lock()

    async def save(self, session: DialogSession) -> None:
        async with self._lock:
            if session.external_ref:
                self._sessions[session.external_ref.ref_id] = session

    async def get_by_external_ref(
        self, session_red: ExternalSessionRef
    ) -> DialogSession | None:
        async with self._lock:
            return self._sessions.get(session_red.ref_id)
