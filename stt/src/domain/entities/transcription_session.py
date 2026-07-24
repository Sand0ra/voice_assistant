from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID, uuid4

from domain.enums import TranscriptionSessionStatus
from domain.value_objects.external_session_ref import ExternalSessionRef


@dataclass
class TranscriptionSession:
    id: UUID = field(default_factory=uuid4)
    external_ref: ExternalSessionRef | None = None
    status: TranscriptionSessionStatus = TranscriptionSessionStatus.OPEN
    chunks_received: int = 0
    started_at: datetime | None = None
    closed_at: datetime | None = None

    def register_chunk(self) -> None:
        if self.status != TranscriptionSessionStatus.OPEN:
            raise ValueError(self.status, "register_chunk")
        self.chunks_received += 1

    def close(self) -> None:
        if self.status != TranscriptionSessionStatus.OPEN:
            raise ValueError(self.status, TranscriptionSessionStatus.CLOSED)
        self.status = TranscriptionSessionStatus.CLOSED
        self.closed_at = datetime.now()

    def fail(self, reason: str) -> None:
        self.status = TranscriptionSessionStatus.FAILED
        self.closed_at = datetime.now()
