
from domain.interfaces.clients.llm import ILLMClient
from domain.interfaces.resolvers.command_resolver import ICommandResolver
from domain.interfaces.resolvers.strategy import ICommandResolverStrategy
from domain.value_objects.command import Command


class CompositeCommandResolver(ICommandResolver):
    fast_strategy: ICommandResolverStrategy
    llm_client: ILLMClient

    async def resolve(self, transcript: str) -> list[Command]:
        fast_match = await self.fast_strategy.try_match(transcript)
        if fast_match is not None:
            return fast_match

        await self.llm_client.resolve_intents(transcript)
