from dataclasses import dataclass

from domain.enums import IntentType


@dataclass(frozen=True)
class Command:
    intent: IntentType
    parameters: dict[str, str]
    confidence: float
    raw_transcript: str

    def __post_init__(self) -> None:
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be between 0 and 1")
