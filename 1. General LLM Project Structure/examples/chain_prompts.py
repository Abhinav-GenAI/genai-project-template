from generative_ai_project.src.prompt_engineering.chainer import PromptChain
from generative_ai_project.src.llm.gpt_client import GPTClient

def main():
    client = GPTClient()
    
    def step1_idea(topic):
        return client.generate(f"Generate a blog post idea about {topic}")
        
    def step2_outline(idea):
        return client.generate(f"Create an outline for this blog post idea: {idea}")
        
    def step3_intro(outline):
        return client.generate(f"Write an introduction based on this outline: {outline}")

    chain = PromptChain([step1_idea, step2_outline, step3_intro])
    
    topic = "Artificial Intelligence in Healthcare"
    result = chain.run(topic)
    print(f"Final Result (Introduction):\n{result}")

if __name__ == "__main__":
    main()
