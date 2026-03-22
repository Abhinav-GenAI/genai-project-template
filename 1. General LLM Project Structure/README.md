# Generative AI Project

This project is a modular framework for building Generative AI applications. It includes support for multiple LLM providers (OpenAI, Anthropic), prompt engineering utilities, and a structured approach to data handling.

## Project Structure

```
generative_ai_project/
│
├── config/                 # Configuration files
│   ├── model_config.yaml   # Model settings
│   ├── prompt_templates.yaml # Prompt templates
│   └── logging_config.yaml # Logging setup
│
├── src/                    # Source code
│   ├── llm/                # LLM client wrappers
│   ├── prompt_engineering/ # Prompt management and chaining
│   ├── utils/              # Utilities (rate limiting, caching, etc.)
│   ├── handlers/           # Error handlers
│   └── data/               # Data storage (cache, prompts, outputs)
│
├── examples/               # Usage examples
├── notebooks/              # Jupyter notebooks for experimentation
├── requirements.txt        # Project dependencies
├── setup.py                # Package setup script
└── Dockerfile              # Docker configuration
```

## Getting Started

1.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Set up environment variables:**
    Set `OPENAI_API_KEY` and `ANTHROPIC_API_KEY` in your environment.

3.  **Run an example:**
    ```bash
    python examples/basic_completion.py
    ```

## Features

-   **Multi-Provider Support:** Easily switch between OpenAI and Anthropic models.
-   **Prompt Engineering:** Manage templates, few-shot examples, and prompt chains.
-   **Utilities:** Built-in rate limiting, token counting, and caching.
-   **Robust Error Handling:** Centralized error management for API interactions.

generative_ai_project/
│
├── config/
│   ├── __init__.py
│   ├── model_config.yaml
│   ├── prompt_templates.yaml
│   └── logging_config.yaml
│
├── src/
│   ├── llm/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── claude_client.py
│   │   ├── gpt_client.py
│   │   └── utils.py
│   │
│   ├── prompt_engineering/
│   │   ├── __init__.py
│   │   ├── templates.py
│   │   ├── few_shot.py
│   │   └── chainer.py
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── rate_limiter.py
│   │   ├── token_counter.py
│   │   ├── cache.py
│   │   └── logger.py
│   │
│   ├── handlers/
│   │   ├── __init__.py
│   │   └── error_handler.py
│   │
│   └── data/
│       ├── cache/
│       ├── prompts/
│       ├── outputs/
│       └── embeddings/
│
├── examples/
│   ├── basic_completion.py
│   ├── chat_session.py
│   └── chain_prompts.py
│
├── notebooks/
│   ├── prompt_testing.ipynb
│   ├── response_analysis.ipynb
│   └── model_experimentation.ipynb
│
├── requirements.txt
├── setup.py
├── README.md
└── Dockerfile