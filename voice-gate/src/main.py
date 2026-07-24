import asyncio
import logging
import signal

from core.ioc.container import Container
from core.settings.setup import load_settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("voice-gate")


async def main() -> None:

    container = Container(load_settings())
    use_case = container.build_voice_session_loop()

    stop_event = asyncio.Event()
    loop = asyncio.get_running_loop()

    def handle_stop() -> None:
        logger.info("Shutdown signal received")
        stop_event.set()

    try:
        loop.add_signal_handler(signal.SIGINT, handle_stop)
    except NotImplementedError:
        # Windows: asyncio поддерживает через add_signal_handler только частично
        signal.signal(signal.SIGINT, lambda *_: handle_stop())

    run_task = asyncio.create_task(use_case.execute())
    stop_task = asyncio.create_task(stop_event.wait())

    done, pending = await asyncio.wait({run_task, stop_task}, return_when=asyncio.FIRST_COMPLETED)

    for task in pending:
        task.cancel()

    await container.shutdown()

    if run_task in done:
        run_task.result()


if __name__ == "__main__":
    asyncio.run(main())
