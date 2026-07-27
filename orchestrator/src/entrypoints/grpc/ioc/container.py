from functools import cached_property

from application.use_cases.append_chunk import AppendAudioChunkUseCase
from application.use_cases.close_dialog import CloseDialogSessionUseCase
from application.use_cases.execute import ExecuteCommandUseCase
from application.use_cases.proccessing_dialog import ProcessDialogSessionUseCase
from application.use_cases.resolve_command import ResolveCommandUseCase
from application.use_cases.start_dialog import StartDialogSessionUseCase
from entrypoints.grpc.servicers.orchestrator import OrchestratorServicer
from entrypoints.grpc.settings.setup import Settings
from infrastructure.clients.contracts import skills_pb2_grpc, stt_pb2_grpc
from infrastructure.clients.skills import GrpcSkillsClient
from infrastructure.clients.stt import GrpcSTTClient
from infrastructure.clients.tts import GrpcTTSClient
from infrastructure.repositories.in_memory_session import (
    InMemoryDialogSessionRepository,
)
from infrastructure.resolvers.composite import CompositeCommandResolver
from infrastructure.resolvers.strategy import RegexCommandResolverStrategy
import grpc


class Container:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    @cached_property
    def session_repo(self) -> InMemoryDialogSessionRepository:
        return InMemoryDialogSessionRepository()

    @cached_property
    def stt_channel(self) -> grpc.aio.Channel:
        return grpc.aio.insecure_channel(self.settings.stt.address)

    @cached_property
    def skills_channel(self) -> grpc.aio.Channel:
        return grpc.aio.insecure_channel(self.settings.skills.address)

    @cached_property
    def stt_client(self) -> GrpcSTTClient:
        stt_channel = grpc.aio.insecure_channel(self.settings.stt.address)
        stt_stub = stt_pb2_grpc.STTServiceStub(stt_channel)
        return GrpcSTTClient(stt_stub)

    @cached_property
    def skills_client(self) -> GrpcSkillsClient:
        skills_channel = grpc.aio.insecure_channel(self.settings.skills.address)
        skills_stub = skills_pb2_grpc.SkillsStub(skills_channel)
        return GrpcSkillsClient(skills_stub)

    @cached_property
    def tts_client(self) -> GrpcTTSClient:
        return GrpcTTSClient()

    @cached_property
    def strategy_resolver(self):
        return RegexCommandResolverStrategy()

    @cached_property
    def composite_resolver(self):
        return CompositeCommandResolver()

    @property
    def start_dialog_uc(self):
        return StartDialogSessionUseCase(self.session_repo)

    @property
    def append_chunk_uc(self):
        return AppendAudioChunkUseCase(self.stt_client)

    @property
    def resolve_command_uc(self):
        return ResolveCommandUseCase(self.session_repo, self.composite_resolver)

    @property
    def proccessing_dialog_uc(self):
        return ProcessDialogSessionUseCase(
            self.close_dialog_uc, self.resolve_command_uc, self.execute_command_uc
        )

    @property
    def close_dialog_uc(self):
        return CloseDialogSessionUseCase(self.session_repo, self.stt_client)

    @property
    def execute_command_uc(self):
        return ExecuteCommandUseCase(
            self.session_repo, self.skills_client, self.tts_client
        )

    @property
    def orc_servicer(self):
        return OrchestratorServicer(
            start_dialog_uc=self.start_dialog_uc,
            append_chunk_uc=self.append_chunk_uc,
            finalize_dialog_uc=self.proccessing_dialog_uc,
        )

    async def close(self) -> None:
        if "stt_channel" in self.__dict__:
            await self.stt_channel.close()
        if "skills_channel" in self.__dict__:
            await self.skills_channel.close()
