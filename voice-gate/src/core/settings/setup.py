from dataclasses import dataclass, field

import typed_settings as ts

from core.settings.audio import AudioConfig
from core.settings.orchestrator import OrchestratorConfig
from core.settings.audio import AudioConfig
from core.settings.orchestrator import OrchestratorConfig


@dataclass
class Settings:
    orchestrator: OrchestratorConfig = field(default_factory=OrchestratorConfig)
    audio: AudioConfig = field(default_factory=AudioConfig)


def load_settings() -> Settings:
    return ts.load(
        Settings,
        appname="",
        config_files=[".env"],
        env_nested_delimiter="__",
    )
