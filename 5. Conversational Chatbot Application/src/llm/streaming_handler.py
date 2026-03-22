from typing import Generator

class StreamingHandler:
    """
    Handles streaming responses from the LLM.
    """
    def stream_response(self, generator: Generator):
        for chunk in generator:
            yield chunk
