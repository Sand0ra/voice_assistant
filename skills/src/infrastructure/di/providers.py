from functools import cached_property

from application.use_cases.execute_command import ExecuteSkillCommandUseCase
from domain.enums import IntentType
from domain.interfaces.registry import ICommandHandlerRegistry
from infrastructure.handlers.launch_app import LaunchAppCommandHandler
from infrastructure.registry import DictCommandHandlerRegistry
from infrastructure.settings import Settings
from presentation.grpc.handler import SkillsServicer


class HandlersProvider:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    @cached_property
    def launch_app_handler(self) -> LaunchAppCommandHandler:
        return LaunchAppCommandHandler()


class RegistryProvider:
    def __init__(self, handlers_provider: HandlersProvider) -> None:
        self._handlers = handlers_provider

    @cached_property
    def command_registry(self) -> ICommandHandlerRegistry:
        return DictCommandHandlerRegistry(
            handlers={
                IntentType.LAUNCH_APP: self._handlers.launch_app_handler,
            }
        )


class ApplicationProvider:
    def __init__(self, registry_provider: RegistryProvider) -> None:
        self._registry_provider = registry_provider

    @cached_property
    def execute_command_uc(self) -> ExecuteSkillCommandUseCase:
        return ExecuteSkillCommandUseCase(
            registry=self._registry_provider.command_registry
        )


class PresentationProvider:
    def __init__(self, use_cases_provider: ApplicationProvider) -> None:
        self._use_cases = use_cases_provider

    @cached_property
    def skills_servicer(self) -> SkillsServicer:
        return SkillsServicer(
            execute_command_uc=self._use_cases.execute_command_uc
        )
