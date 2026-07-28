from dataclasses import dataclass


@dataclass
class AudioConfig:
    sample_rate: int = 16000
    channels: int = 1
