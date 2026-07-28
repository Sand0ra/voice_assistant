import asyncio
import logging
import signal

import grpc

from infrastructure.di.container import Container
from presentation.grpc.schemas import skills_pb2_grpc
from infrastructure.settings import load_settings

logger = logging.getLogger(__name__)


class Application:
    def __init__(self, container: Container) -> None:
        self._container = container
        self._server: grpc.aio.Server | None = None

    async def start(self) -> None:
        self._server = grpc.aio.server()
        skills_pb2_grpc.add_SkillsServiceServicer_to_server(
            self._container.skills_servicer, self._server
        )

        settings = self._container.settings
        address = f"{settings.app.host}:{settings.app.port}"
        self._server.add_insecure_port(address)

        logger.info("Starting gRPC STT Server on %s...", address)
        await self._server.start()

    async def stop(self, grace: float = 5.0) -> None:
        if self._server:
            logger.info("Stopping gRPC server...")
            await self._server.stop(grace)
            logger.info("Server stopped successfully.")

    async def run_until_shutdown(self) -> None:
        await self.start()

        stop_event = asyncio.Event()
        loop = asyncio.get_running_loop()

        for sig in (signal.SIGINT, signal.SIGTERM):
            loop.add_signal_handler(sig, stop_event.set)

        await stop_event.wait()
        await self.stop()


async def main() -> None:
    settings = load_settings()
    container = Container(settings=settings)
    app = Application(container=container)

    await app.run_until_shutdown()


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )

    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
