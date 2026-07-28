from dataclasses import dataclass


@dataclass(frozen=True)
class ExternalSessionRef:
    ref_id: str  # session_id из voice-gate
