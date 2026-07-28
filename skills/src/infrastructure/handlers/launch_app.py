from domain.value_objects.command import CommandResult
from skills.src.domain.interfaces.handler import ICommandHandler


class LaunchAppCommandHandler(ICommandHandler):
    async def execute(self, parameters: dict[str, str]) -> CommandResult:
        app_name = parameters.get("app_name")

        if not app_name:
            return CommandResult(
                success=False,
                message="Не указано название приложения для запуска.",
                data={},
            )

        # Логика взаимодействия с ОС (например, через subprocess или системный сервис)
        # os_adapter.open_app(app_name)

        return CommandResult(success=True, message=f"Запускаю {app_name}.", data={})
