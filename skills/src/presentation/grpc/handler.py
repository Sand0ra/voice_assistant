from application.use_cases.execute_command import ExecuteSkillCommandUseCase
from grpc.aio import ServicingContext
from domain.enums import IntentType
from domain.value_objects.command import Command
from presentation.grpc.schemas import skills_pb2, skills_pb2_grpc


class SkillsServicer(skills_pb2_grpc.SkillsServiceServicer):
    def __init__(self, execute_command_uc: ExecuteSkillCommandUseCase):
        self._execute_command_uc = execute_command_uc

    async def ExecuteCommand(
        self, request: skills_pb2.Command, context: ServicingContext
    ) -> skills_pb2.CommandResult:
        command = Command(
            intent=IntentType(request.intent),
            confidence=request.confidence,
            raw_transcript=request.raw_transcript,
            parameters=dict(request.parameters),
        )
        result = await self._execute_command_uc.execute(command)

        return skills_pb2.CommandResult(
            success=result.success, message=result.message, data=result.data
        )
