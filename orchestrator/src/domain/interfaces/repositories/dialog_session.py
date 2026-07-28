from typing import Protocol

from domain.entities.dialog_session import DialogSession
from domain.value_objects.external_session_ref import ExternalSessionRef


class IDialogSessionRepository(Protocol):
    async def save(self, session: DialogSession) -> None: ...
    async def get_by_external_ref(self, ref: ExternalSessionRef) -> DialogSession: ...
