from typing import List, Dict, Any

class PromptBuilder:
    """
    Constructs prompts for RAG.
    """
    def __init__(self, template: str = None):
        self.template = template or """
        You are a helpful assistant. Use the following context to answer the question.
        
        Context:
        {context}
        
        Question:
        {question}
        
        Answer:
        """

    def build(self, question: str, context_docs: List[Dict[str, Any]]) -> str:
        """
        Build the final prompt.
        """
        context_str = "\n\n".join([doc['content'] for doc in context_docs])
        return self.template.format(context=context_str, question=question)
