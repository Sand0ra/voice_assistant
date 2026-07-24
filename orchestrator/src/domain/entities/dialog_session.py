from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import UUID, uuid4

from domain.enums import DialogSessionStatus
from domain.value_objects.command import Command, CommandResult
from domain.value_objects.external_session_ref import ExternalSessionRef
@dataclass
class DialogSession:
    id: UUID = field(default_factory=uuid4)
    external_ref: ExternalSessionRef | None = None
    status: DialogSessionStatus = DialogSessionStatus.RECEIVING_AUDIO

    transcript: str | None = None
    resolved_commands: list[Command] | None = None
    results: list[CommandResult] | None = None
    error_reason: str | None = None

    started_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    completed_at: datetime | None = None

    def mark_audio_finished(self) -> None:
        """Стрим аудио завершен, переходим к расшифровке"""
        self.status = DialogSessionStatus.TRANSCRIBING

    def mark_transcribed(self, text: str) -> None:
        """Текст получен от STT"""
        self.transcript = text

    def mark_command_resolved(self, commands: list[Command]) -> None:
        """Определили, какую команду надо выполнить"""
        self.resolved_commands = commands
        self.status = DialogSessionStatus.COMMAND_RESOLVED

    def mark_executing(self) -> None:
        """Начали выполнение команды или запроса к LLM"""
        self.status = DialogSessionStatus.EXECUTING

    def mark_executed(self, results: list[CommandResult]) -> None:
        """Команда выполнена, получили результат"""
        self.results = results

    def mark_responding(self) -> None:
        """Перешли к озвучке/отправке ответа пользователю"""
        self.status = DialogSessionStatus.RESPONDING

    def complete(self) -> None:
        """Успешный финал сессии"""
        self.status = DialogSessionStatus.COMPLETED
        self.completed_at = datetime.now(timezone.utc)

    def fail(self, reason: str) -> None:
        """Ошибка на любом этапе"""
        self.status = DialogSessionStatus.FAILED
        self.error_reason = reason
        self.completed_at = datetime.now(timezone.utc)
