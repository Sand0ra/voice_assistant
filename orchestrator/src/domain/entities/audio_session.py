from dataclasses import dataclass, field
from enum import Enum
import time


class SessionStatus(str, Enum):
    IDLE = "idle"
    RECORDING = "recording"
    PROCESSING = "processing"
    COMPLETED = "completed"


@dataclass
class AudioSession:
    id: str
    keyword: str = ""
    confidence: float = 0.0
    status: SessionStatus = SessionStatus.RECORDING
    chunks: list[bytes] = field(default_factory=list)
    created_at: float = field(default_factory=time.time)

    def add_chunk(self, chunk_data: bytes) -> None:
        if self.status != SessionStatus.RECORDING:
            raise # add exception
        self.chunks.append(chunk_data)

    def get_full_audio(self) -> bytes:
        return b"".join(self.chunks)

    def complete(self) -> None:
        self.status = SessionStatus.PROCESSING
