from application.base.use_case import UseCase


class ResolveCommandUseCase(UseCase):
    async def execute(self, text: str) -> None: ...
