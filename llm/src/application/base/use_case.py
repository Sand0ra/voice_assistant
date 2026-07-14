from typing import Protocol, TypeVar

from src.application.base.dto import DTO

InputDTO = TypeVar("InputDTO", bound=DTO, contravariant=True)
OutputDTO = TypeVar("OutputDTO", bound=DTO, covariant=True)


class UseCase(Protocol[InputDTO, OutputDTO]):
    async def execute(self, input_dto: InputDTO) -> OutputDTO:
        raise NotImplementedError()
