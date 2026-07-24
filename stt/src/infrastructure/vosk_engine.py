import json
import asyncio
from uuid import UUID
from vosk import Model, KaldiRecognizer

from domain.interfaces.stt_engine import ISTTEngine
from domain.value_objects.transcription_result import TranscriptionResult


class VoskRecognizeEngine(ISTTEngine):
    def __init__(self, model_path: str | None = None) -> None:
        if model_path:
            self._model = Model(model_path)
        else:
            self._model = Model(model_name="voskSmallFr", lang="ru")
        self._recognizers: dict[UUID, KaldiRecognizer] = {}

    async def transcribe(
        self, session_id: UUID, audio: bytes, sample_rate: int
    ) -> TranscriptionResult:
        if session_id not in self._recognizers:
            self._recognizers[session_id] = KaldiRecognizer(self._model, sample_rate)

        recognizer = self._recognizers[session_id]

        is_speech_ended = await asyncio.to_thread(recognizer.AcceptWaveform, audio)

        if is_speech_ended:
            res = json.loads(recognizer.Result())
            if text := res.get("text"):
                return TranscriptionResult(text=text, language="ru", confidence=1.0)

        return TranscriptionResult(text="", language="ru", confidence=0.0)

    async def finalize_session(self, session_id: UUID) -> TranscriptionResult:
        recognizer = self._recognizers.pop(session_id, None)
        if not recognizer:
            return TranscriptionResult(text="", language="ru", confidence=0.0)

        final_res = json.loads(await asyncio.to_thread(recognizer.FinalResult))
        final_text = final_res.get("text", "")

        return TranscriptionResult(
            text=final_text,
            language="ru",
            confidence=1.0 if final_text else 0.0
        )
