from dataclasses import dataclass

from application.use_cases.close_dialog import CloseDialogSessionUseCase
from application.use_cases.execute import ExecuteCommandUseCase
from application.use_cases.resolve_command import ResolveCommandUseCase
from domain.value_objects.external_session_ref import ExternalSessionRef


@dataclass
class ProcessDialogSessionUseCase:
    close_session: CloseDialogSessionUseCase
    resolve_command: ResolveCommandUseCase
    execute_command: ExecuteCommandUseCase

    async def execute(self, external_ref: ExternalSessionRef) -> None:
        transcription = await self.close_session.execute(external_ref=external_ref)

        commands = await self.resolve_command.execute(
            external_ref=external_ref, text=transcription.text
        )

        await self.execute_command.execute(external_ref=external_ref, commands=commands)
