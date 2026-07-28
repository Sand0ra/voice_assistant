from infrastructure.di.providers import (
    HandlersProvider,
    PresentationProvider,
    RegistryProvider,
    ApplicationProvider,
)
from infrastructure.settings import Settings
from presentation.grpc.handler import SkillsServicer


class Container:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

        self.handlers = HandlersProvider(self.settings)
        self.registry = RegistryProvider(self.handlers)
        self.application = ApplicationProvider(self.registry)
        self.presentation = PresentationProvider(self.application)

    @property
    def skills_servicer(self) -> SkillsServicer:
        return self.presentation.skills_servicer
