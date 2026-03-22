from typing import List, Dict

class FewShotExample:
    def __init__(self, input_text: str, output_text: str):
        self.input_text = input_text
        self.output_text = output_text

    def format(self) -> str:
        return f"Input: {self.input_text}\nOutput: {self.output_text}"

class FewShotPrompt:
    def __init__(self, examples: List[FewShotExample], prefix: str = "", suffix: str = ""):
        self.examples = examples
        self.prefix = prefix
        self.suffix = suffix

    def format(self, input_text: str) -> str:
        examples_str = "\n\n".join([e.format() for e in self.examples])
        return f"{self.prefix}\n\n{examples_str}\n\nInput: {input_text}\nOutput: {self.suffix}"
