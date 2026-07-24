from enum import Enum

class TranscriptionSessionStatus(str, Enum):
    OPEN = "open"
    CLOSED = "closed"
    FAILED = "failed"