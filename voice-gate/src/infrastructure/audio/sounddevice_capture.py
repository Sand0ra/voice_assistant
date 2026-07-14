import asyncio
from collections.abc import AsyncIterator

import sounddevice as sd
from domain.interfaces.audio_capture import IAudioCapture
from domain.value_objects.audio_chunk import AudioChunk


class SoundDeviceCapture(IAudioCapture):
    def __init__(
        self, sample_rate: int = 16000, channels: int = 1, block_size: int = 512
    ) -> None:
        self._sample_rate = sample_rate
        self._channels = channels
        self._block_size = block_size

    async def stream(self) -> AsyncIterator[AudioChunk]:
        loop = asyncio.get_running_loop()
        queue: asyncio.Queue[bytes] = asyncio.Queue()

        def callback(indata, frames, time_info, status) -> None:
            loop.call_soon_threadsafe(queue.put_nowait, bytes(indata))

        sequence = 0
        with sd.RawInputStream(
            samplerate=self._sample_rate,
            channels=self._channels,
            dtype="int16",
            blocksize=self._block_size,
            callback=callback,
        ):
            while True:
                data = await queue.get()
                yield AudioChunk(
                    data=data,
                    sample_rate=self._sample_rate,
                    channels=self._channels,
                    sequence_number=sequence,
                )
                sequence += 1
