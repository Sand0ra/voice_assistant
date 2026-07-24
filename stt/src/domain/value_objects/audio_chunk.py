from dataclasses import dataclass

from domain.common.value_objects.base import ValueObject


@dataclass(frozen=True, slots=True, repr=False)
class AudioChunk(ValueObject):
    data: bytes
    sample_rate: int
    channels: int
    sequence_number: int

    def __post_init__(self) -> None:
        if not self.data:
            raise ValueError("AudioChunk cannot be empty")
        if self.sample_rate <= 0:
            raise ValueError("sample_rate must be positive")
        if self.channels not in (1, 2):
            raise ValueError("only mono/stereo audio is supported")
