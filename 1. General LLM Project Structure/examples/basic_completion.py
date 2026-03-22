from generative_ai_project.src.llm.gpt_client import GPTClient
from generative_ai_project.src.prompt_engineering.templates import TemplateManager

def main():
    # Initialize client
    client = GPTClient()
    
    # Simple generation
    response = client.generate("Tell me a joke about Python programming.")
    print(f"Response:\n{response}")

if __name__ == "__main__":
    main()
