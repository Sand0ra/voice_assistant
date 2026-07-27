import asyncio
import logging
import signal

import grpc

from entrypoints.grpc.contracts import orchestrator_pb2_grpc
from entrypoints.grpc.ioc.container import Container
from entrypoints.grpc.settings import load_settings


logger = logging.getLogger(__name__)


class Application:
    def __init__(self, container: Container) -> None:
        self._container = container
        self._server: grpc.aio.Server | None = None

    async def start(self) -> None:
        self._server = grpc.aio.server()
        orchestrator_pb2_grpc.add_OrchestratorServicer_to_server(
            self._container.orc_servicer, self._server
        )

        settings = self._container.settings
        address = f"{settings.app.host}:{settings.app.port}"
        self._server.add_insecure_port(address)

        logger.info("Starting gRPC STT Server on %s...", address)
        await self._server.start()

    async def stop(self, grace: float = 5.0) -> None:
        await self._container.close()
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
