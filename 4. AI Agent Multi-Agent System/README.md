# AI Agent / Multi-Agent System

This project provides a framework for building autonomous AI agents and multi-agent systems.

## Project Structure

```
agent_system_project/
├── config/                 # Configuration files
├── src/                    # Source code
│   ├── agents/             # Agent implementations (ReAct, Planning, etc.)
│   ├── tools/              # Tools for agents (Search, Calculator, etc.)
│   ├── memory/             # Memory systems (Short-term, Long-term, Vector)
│   ├── orchestration/      # Task planning and coordination
│   ├── communication/      # Inter-agent communication
│   ├── llm/                # LLM clients and prompt management
│   └── utils/              # Utilities
├── data/                   # Data storage
├── examples/               # Example scripts
├── notebooks/              # Jupyter notebooks
├── tests/                  # Unit tests
└── docker-compose.yml      # Docker composition
```

## Getting Started

1.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Set up environment variables:**
    Create a `.env` file with your API keys (OPENAI_API_KEY, SERPER_API_KEY, etc.).

3.  **Run an example:**
    ```bash
    python examples/simple_agent.py
    ```

4.  **Run multi-agent collaboration:**
    ```bash
    python examples/multi_agent_collaboration.py
    ```

## Features

-   **Modular Agents:** Easily create agents with different roles, goals, and tools.
-   **Multi-Agent Orchestration:** Coordinate multiple agents to solve complex tasks.
-   **Memory Systems:** Support for short-term, long-term, and vector memory.
-   **Tooling:** Extensible tool system for agents to interact with the world.
