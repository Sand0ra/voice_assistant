from entrypoints.grpc.settings import AppSettings, STTSettings, SkillsSettings, LLMSettings
import typed_settings as ts

class Settings:
    stt: STTSettings
    skills: SkillsSettings
    llm: LLMSettings
    app: AppSettings


def load_settings() -> Settings:
    return ts.load(
        Settings,
        appname="",
        config_files=[".env"],
        env_nested_delimiter="__",
    )
