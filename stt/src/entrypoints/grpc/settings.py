import typed_settings as ts
from dataclasses import dataclass, field


@dataclass
class AppSettings:
    host: str = "[::]"
    port: int = 50051


@dataclass
class VoskEngineSettings:
    vosk_model_path: str | None = None


@dataclass
class Settings:
    app: AppSettings = field(default_factory=AppSettings)
    vosk_engine: VoskEngineSettings = field(default_factory=VoskEngineSettings)


def load_settings() -> Settings:
    return ts.load(
        Settings,
        appname="",
        config_files=[".env"],
        env_nested_delimiter="__",
    )
