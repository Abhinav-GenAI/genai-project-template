from typing import List, Callable, Any

class PromptChain:
    def __init__(self, steps: List[Callable[[Any], Any]]):
        self.steps = steps

    def run(self, initial_input: Any) -> Any:
        result = initial_input
        for step in self.steps:
            result = step(result)
        return result

    async def run_async(self, initial_input: Any) -> Any:
        result = initial_input
        for step in self.steps:
            if hasattr(step, 'run_async'):
                 result = await step.run_async(result)
            else:
                 result = step(result)
        return result
