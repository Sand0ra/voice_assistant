from dataclasses import dataclass


@dataclass
class AppSettings:
    host: str
    port: int