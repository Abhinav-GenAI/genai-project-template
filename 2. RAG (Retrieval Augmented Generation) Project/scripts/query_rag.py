import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# from src.pipeline.rag_pipeline import RAGPipeline

def main():
    query = input("Enter your query: ")
    print(f"Processing query: {query}")
    # pipeline = RAGPipeline(...)
    # response = pipeline.run(query)
    # print(f"Response: {response}")

if __name__ == "__main__":
    main()
