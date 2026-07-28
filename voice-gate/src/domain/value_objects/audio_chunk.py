from dataclasses import dataclass


@dataclass(frozen=True)
class AudioChunk:
    data: bytes
    sample_rate: int
    channels: int
    sequence_number: int  # порядковый номер чанка внутри сессии
