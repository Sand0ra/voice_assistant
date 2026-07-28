
from dataclasses import dataclass

from domain.common.value_objects.base import ValueObject


@dataclass(frozen=True, slots=True, repr=False)
class TranscriptionResult(ValueObject):
    text: str
    language: str
    confidence: float

    def __post_init__(self) -> None:
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be between 0 and 1")
