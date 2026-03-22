from ..retrieval.retriever import Retriever
from ..generation.llm_client import LLMClient
from ..generation.prompt_builder import PromptBuilder

class RAGPipeline:
    """
    End-to-end RAG pipeline.
    """
    def __init__(self, retriever: Retriever, llm_client: LLMClient, prompt_builder: PromptBuilder):
        self.retriever = retriever
        self.llm_client = llm_client
        self.prompt_builder = prompt_builder

    def run(self, query: str) -> str:
        """
        Execute the RAG pipeline.
        """
        # 1. Retrieve relevant documents
        docs = self.retriever.retrieve(query)
        
        # 2. Build prompt with context
        prompt = self.prompt_builder.build(query, docs)
        
        # 3. Generate answer
        answer = self.llm_client.generate(prompt)
        
        return answer
