from generative_ai_project.src.llm.gpt_client import GPTClient

def main():
    client = GPTClient()
    history = []
    
    print("Chat Session (type 'quit' to exit)")
    while True:
        user_input = input("You: ")
        if user_input.lower() == 'quit':
            break
            
        # In a real app, we'd manage history properly
        prompt = f"History: {history}\nUser: {user_input}"
        response = client.generate(prompt)
        
        print(f"AI: {response}")
        history.append((user_input, response))

if __name__ == "__main__":
    main()
