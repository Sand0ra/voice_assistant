from domain.interfaces.clients.skills import ISkillsClient
from domain.value_objects.command import Command, CommandResult
from infrastructure.clients.contracts import skills_pb2, skills_pb2_grpc


class GrpcSkillsClient(ISkillsClient):
    def __init__(self, stub: skills_pb2_grpc.SkillsStub) -> None:
        self._stub = stub

    async def execute(self, command: Command) -> CommandResult:
        proto_command = skills_pb2.Command(
            intent=command.intent,
            parameters=command.parameters,
        )

        response: skills_pb2.CommandResult = await self._stub.ExecuteCommand(
            proto_command
        )

        return CommandResult(
            success=response.success,
            message=response.message,
            data=dict(response.data),
        )
