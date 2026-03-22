# RAG (Retrieval Augmented Generation) Project

This project implements a modular RAG pipeline for building Q&A systems over custom data.

## Project Structure

```
rag_project/
├── config/                 # Configuration files
├── src/                    # Source code
│   ├── ingestion/          # Document loading and chunking
│   ├── embeddings/         # Embedding generation
│   ├── vector_store/       # Vector database adapters
│   ├── retrieval/          # Search logic (hybrid, reranking)
│   ├── generation/         # LLM interaction
│   ├── pipeline/           # End-to-end pipeline
│   └── utils/              # Utilities
├── data/                   # Data storage
├── evaluation/             # Evaluation metrics and pipelines
├── api/                    # FastAPI application
├── tests/                  # Unit tests
├── scripts/                # Utility scripts
└── docker-compose.yml      # Docker composition
```

## Getting Started

1.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Set up environment variables:**
    Create a `.env` file with your API keys (OPENAI_API_KEY, PINECONE_API_KEY, etc.).

3.  **Index documents:**
    ```bash
    python scripts/index_documents.py
    ```

4.  **Run the API:**
    ```bash
    python api/main.py
    ```

## Features

-   **Modular Design:** Easily swap vector stores, embedding models, and LLMs.
-   **Advanced Retrieval:** Hybrid search, re-ranking, and query expansion.
-   **Evaluation:** Built-in tools to measure RAG performance.
-   **API First:** Ready-to-deploy FastAPI interface.
