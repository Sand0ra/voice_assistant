from dataclasses import dataclass

from domain.interfaces.resolvers.command_resolver import ICommandResolver
from domain.interfaces.repositories.dialog_session import IDialogSessionRepository
from domain.value_objects.command import Command
from domain.value_objects.external_session_ref import ExternalSessionRef


@dataclass
class ResolveCommandUseCase:
    repo: IDialogSessionRepository
    resolver: ICommandResolver

    async def execute(self, external_ref: ExternalSessionRef, text: str) -> list[Command]:
        session = await self.repo.get_by_external_ref(ref=external_ref)
        commands = await self.resolver.resolve(transcript=text)

        session.mark_command_resolved(commands)
        await self.repo.save(session)

        return commands
