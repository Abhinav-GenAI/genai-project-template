# Vector Database & Embedding Service

A high-performance vector database service with embedding generation, indexing, and similarity search.

## Features

- **Embedding Generation:** Support for multiple models (Sentence Transformers, OpenAI)
- **Efficient Indexing:** FAISS-based indices (HNSW, IVF) for fast search
- **Similarity Search:** Cosine, Euclidean, and dot product distances
- **Optimization:** Quantization, compression, and pruning for memory efficiency
- **REST API:** FastAPI-based API for easy integration
- **Monitoring:** Performance metrics and benchmarking tools

## Project Structure

```
vector_db_service/
├── config/                 # Configuration files
├── src/                    # Source code
│   ├── embeddings/         # Embedding generation
│   ├── indexing/           # Vector indexing
│   ├── search/             # Similarity search
│   ├── storage/            # Persistent storage
│   ├── api/                # REST API
│   ├── optimization/       # Performance optimization
│   └── utils/              # Utilities
├── data/                   # Data storage
├── models/                 # Embedding models
├── benchmarks/             # Performance benchmarks
├── tests/                  # Unit tests
└── scripts/                # Utility scripts
```

## Getting Started

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Build an index:**
   ```bash
   python scripts/build_index.py
   ```

3. **Start the API server:**
   ```bash
   python src/api/main.py
   ```

4. **Run benchmarks:**
   ```bash
   python scripts/benchmark.py
   ```

## API Endpoints

- `POST /api/embed` - Generate embeddings
- `POST /api/search` - Search for similar vectors
- `POST /api/index/create` - Create a new index
- `GET /health` - Health check
