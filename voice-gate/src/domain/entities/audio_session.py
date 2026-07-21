from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID, uuid4

from domain.enums import AudioSessionStatus
from domain.exceptions import InvalidSessionTransition


@dataclass
class AudioCaptureSession:
    id: UUID = field(default_factory=uuid4)
    status: AudioSessionStatus = AudioSessionStatus.IDLE
    started_at: datetime | None = None
    ended_at: datetime | None = None
    chunks_streamed: int = 0

    def trigger(self) -> None:
        if self.status != AudioSessionStatus.IDLE:
            raise InvalidSessionTransition(self.status, AudioSessionStatus.TRIGGERED)
        self.status = AudioSessionStatus.TRIGGERED
        self.started_at = datetime.utcnow()

    def start_streaming(self) -> None:
        self.status = AudioSessionStatus.STREAMING

    def complete(self) -> None:
        self.status = AudioSessionStatus.COMPLETED
        self.ended_at = datetime.utcnow()
