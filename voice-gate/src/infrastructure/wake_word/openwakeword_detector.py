from datetime import datetime

import numpy as np
from openwakeword.model import Model

from domain.interfaces.wake_word_detector import IWakeWordDetector
from domain.value_objects.audio_chunk import AudioChunk
from domain.value_objects.wake_word_detection import WakeWordDetection


class OpenWakeWordDetector(IWakeWordDetector):
    def __init__(self, model_path: str, threshold: float = 0.5) -> None:
        self._model = Model(wakeword_models=[model_path])
        self._threshold = threshold

    def process(self, chunk: AudioChunk) -> WakeWordDetection | None:
        audio = np.frombuffer(chunk.data, dtype=np.int16)
        predictions = self._model.predict(audio)
        for keyword, score in predictions.items():
            if score >= self._threshold:
                return WakeWordDetection(
                    keyword=keyword,
                    confidence=float(score),
                    detected_at=datetime.utcnow(),
                )
        return None
