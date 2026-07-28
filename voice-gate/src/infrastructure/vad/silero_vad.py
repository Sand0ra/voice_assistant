import numpy as np
import torch

from domain.interfaces.voice_activity_detector import IVoiceActivityDetector
from domain.value_objects.audio_chunk import AudioChunk


class SileroVAD(IVoiceActivityDetector):
    def __init__(self, threshold: float = 0.5) -> None:
        self._model, _ = torch.hub.load(
            repo_or_dir="snakers4/silero-vad",
            model="silero_vad",
            trust_repo=True,
        )
        self._threshold = threshold

    def is_speech(self, chunk: AudioChunk) -> bool:
        audio = np.frombuffer(chunk.data, dtype=np.int16).astype(np.float32) / 32768.0
        with torch.no_grad():
            prob = self._model(torch.from_numpy(audio), chunk.sample_rate).item()
        return prob >= self._threshold
