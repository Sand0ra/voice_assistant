from dataclasses import dataclass

from domain.enums import IntentType
from domain.interfaces.clients.skills import ISkillsClient
from domain.interfaces.clients.tts import ITTSClient
from domain.interfaces.repositories.dialog_session import IDialogSessionRepository
from domain.value_objects.command import Command, CommandResult
from domain.value_objects.external_session_ref import ExternalSessionRef


@dataclass
class ExecuteCommandUseCase:
    repo: IDialogSessionRepository
    skills: ISkillsClient
    tts: ITTSClient

    async def execute(
        self, external_ref: ExternalSessionRef, commands: list[Command]
    ) -> list[CommandResult]:
        session = await self.repo.get_by_external_ref(ref=external_ref)

        results = [await self._execute_one(command) for command in commands]

        session.mark_executed(results)
        await self.repo.save(session)

        combined_message = " ".join(r.message for r in results)
        await self.tts.speak(combined_message)

        return results

    async def _execute_one(self, command: Command) -> CommandResult:
        if command.intent is IntentType.GENERAL_QUERY:
            return CommandResult(
                success=True, message=command.parameters.get("answer", ""), data={}
            )

        try:
            return await self.skills.execute(command)
        except Exception:
            return CommandResult(
                success=False,
                message=f"Не удалось выполнить: {command.intent.value} | {command.parameters}",
                data={},
            )
