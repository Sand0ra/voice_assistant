from typing import Protocol, TypeVar

from src.application.base.dto import DTO

InputDTO = TypeVar("InputDTO", bound=DTO, contravariant=True)
OutputDTO = TypeVar("OutputDTO", bound=DTO, covariant=True)


class UseCase(Protocol[InputDTO, OutputDTO]):
    """Запрос → ответ. Для команд с чётким началом и концом
    (LaunchApplication, SearchFiles, StartDialogSession и т.д.)."""

    async def execute(self, input_dto: InputDTO) -> OutputDTO: ...


class RunnableUseCase(Protocol):
    """Долгоживущий процесс без дискретного входа/выхода.
    Работает, пока не остановят (обычно через отмену задачи/CancelledError)."""

    async def execute(self) -> None: ...
