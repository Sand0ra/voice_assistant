from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class WakeWordDetection:
    keyword: str
    confidence: float
    detected_at: datetime
