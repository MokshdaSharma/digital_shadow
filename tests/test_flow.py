import asyncio
from typing import Any

from digital_shadow.agents.agent_manager import AgentManager
from digital_shadow.agents.coding_agent import CodingAgent
from digital_shadow.agents.coordinator import CoordinatorAgent
from digital_shadow.agents.planner_agent import PlannerAgent
from digital_shadow.agents.researcher_agent import ResearcherAgent
from digital_shadow.embeddings.providers.sentence_transformer import SentenceTransformerProvider
from digital_shadow.embeddings.retrieval.retriever import SemanticRetriever
from digital_shadow.llm.base_llm import LLMProvider
from digital_shadow.llm.models.message import Message
from digital_shadow.llm.models.response import LLMResponse
from digital_shadow.llm.models.usage import Usage
from digital_shadow.memory.long_term.long_term_memory import LongTermMemory
from digital_shadow.memory.models.memory_record import MemoryRecord
from digital_shadow.storage.vector_store import QdrantStore


class MockLLMProvider(LLMProvider):
    @property
    def model_name(self) -> str:
        return "mock-model"

    @property
    def provider_name(self) -> str:
        return "mock-provider"

    async def initialize(self) -> None:
        pass

    async def shutdown(self) -> None:
        pass

    async def generate(self, prompt: str, system_prompt: str | None = None, **kwargs: Any) -> LLMResponse:
        # Mock planner response
        if "expert AI Planner" in str(system_prompt):
            return LLMResponse(
                text='["Analyze the requirements", "Write a python script", "Test the script"]',
                model="mock",
                finish_reason="stop",
                usage=Usage()
            )
        
        return LLMResponse(
            text=f"[Mocked Response for: {prompt[:30]}...]",
            model="mock",
            finish_reason="stop",
            usage=Usage()
        )

    async def generate_chat(self, messages: list[Message], **kwargs: Any) -> LLMResponse:
        return await self.generate(messages[-1].content)

    async def generate_embeddings(self, text: str) -> list[float]:
        return [0.1, 0.2, 0.3]

    async def health_check(self) -> bool:
        return True


async def test_memory_and_embeddings():
    print("\n--- Testing Memory and Vector Embeddings ---")
    
    embedder = SentenceTransformerProvider()
    vector_store = QdrantStore(location=":memory:")
    retriever = SemanticRetriever(embedder, vector_store)
    
    await retriever.initialize()
    
    ltm = LongTermMemory(retriever)
    
    record = MemoryRecord(
        content="The Digital Shadow Engine uses Qdrant for semantic search.",
        source="system",
        memory_type="semantic"
    )
    print("Storing memory...")
    await ltm.store(record)
    
    print("Retrieving memory for query 'vector database'...")
    results = await ltm.retrieve("What vector database is used?", limit=1)
    
    for r in results:
        print(f"Retrieved Match: {r.content}")
        print(f"Match Score: {r.metadata.get('retrieval_score')}")


async def test_agents():
    print("\n--- Testing Multi-Agent Swarm ---")
    
    llm = MockLLMProvider()
    
    manager = AgentManager()
    
    planner = PlannerAgent("Planner", llm)
    researcher = ResearcherAgent("Researcher", llm)
    coder = CodingAgent("Coder", llm)
    
    manager.register_agent(planner)
    manager.register_agent(researcher)
    manager.register_agent(coder)
    
    coordinator = CoordinatorAgent("Coordinator", manager)
    
    await manager.initialize_all()
    await coordinator.initialize()
    
    print("Delegating task to Coordinator...")
    results = await coordinator.execute("Build a simple HTTP server", context={})
    
    print("\nWorkflow Results:")
    for step, res in results.items():
        print(f"{step}: {res.text if hasattr(res, 'text') else res}")


async def main():
    try:
        await test_memory_and_embeddings()
        await test_agents()
        print("\nAll Tests Passed Successfully!")
    except Exception as e:
        print(f"\nTest Failed: {e}")

if __name__ == "__main__":
    asyncio.run(main())
