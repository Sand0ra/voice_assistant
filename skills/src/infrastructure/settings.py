import typed_settings as ts

from dataclasses import dataclass


@dataclass
class AppSettings:
    host: str
    port: int


@dataclass
class Settings:
    app: AppSettings


def load_settings() -> Settings:
    return ts.load(
        Settings,
        appname="",
        config_files=[".env"],
        env_nested_delimiter="__",
    )
