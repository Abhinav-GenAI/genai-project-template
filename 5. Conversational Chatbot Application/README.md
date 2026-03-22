# Conversational Chatbot Application

A full-stack conversational AI chatbot with LLM integration, conversation management, and a React frontend.

## Project Structure

```
chatbot_application/
├── config/                 # Configuration files
├── src/                    # Backend source code
│   ├── core/               # Conversation and session management
│   ├── llm/                # LLM integration
│   ├── memory/             # Conversation history and user profiles
│   ├── intent/             # Intent classification and entity extraction
│   ├── response/           # Response generation
│   ├── api/                # FastAPI application
│   ├── database/           # Database models and repository
│   └── utils/              # Utilities
├── frontend/               # React frontend
├── data/                   # Data storage
├── tests/                  # Unit, integration, and E2E tests
└── scripts/                # Utility scripts
```

## Getting Started

### Backend

1.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Set up environment variables:**
    Create a `.env` file with `OPENAI_API_KEY` and other required keys.

3.  **Run migrations:**
    ```bash
    python scripts/migrate_db.py
    ```

4.  **Start the API server:**
    ```bash
    python src/api/main.py
    ```

### Frontend

1.  **Install dependencies:**
    ```bash
    cd frontend
    npm install
    ```

2.  **Start the development server:**
    ```bash
    npm start
    ```

## Features

-   **Conversation Management:** Manages user sessions and conversation history.
-   **LLM Integration:** Supports OpenAI, Anthropic, and local models.
-   **Intent Recognition:** Classifies user intent and extracts entities.
-   **Persistent Storage:** SQLAlchemy-based database for conversations.
-   **React Frontend:** Modern, responsive chat interface.
