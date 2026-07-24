from dataclasses import dataclass

from domain.enums import IntentType


@dataclass(frozen=True)
class Command:
    intent: IntentType
    parameters: dict[str, str]
    confidence: float
    raw_transcript: str


@dataclass(frozen=True)
class CommandResult:
    success: bool
    message: str
    data: dict[str, str]
