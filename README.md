
# Simple Chatbot

### An AI-Powered Conversational Chatbot

Simple Chatbot is an AI-powered conversational application built using **LangGraph, LangChain, and Groq**. It supports natural-language conversations and tool execution through a graph-based workflow, with a FastAPI backend and Streamlit interface.

## Features

- **Conversational AI:** Uses a Qwen model hosted through Groq.
- **Tool Integration:** Executes tools based on user requests.
- **Mathematical Operations:** Performs multiplication using a custom tool.
- **Weather Information:** Retrieves current weather information using the Open-Meteo API.
- **Conversation Memory:** Maintains conversation context using LangGraph's in-memory checkpointing.
- **REST API:** Provides chatbot functionality through FastAPI.
- **Interactive UI:** Offers a chat interface built with Streamlit.
- **CLI Interface:** Supports terminal-based conversations.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM integration and tool management |
| LangGraph | Workflow orchestration and conversation state |
| Groq | LLM inference |
| Qwen | Language model |
| FastAPI | Backend API |
| Streamlit | Frontend interface |
| Open-Meteo | Weather data |
| uv | Dependency and project management |

## Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit UI / CLI]
    B --> C[FastAPI Backend]
    C --> D[LangGraph Workflow]
    D --> E[Qwen via Groq]
    E --> F{Tool Required?}
    F -->|Yes| G[Tool Node]
    G --> H[Math Tool / Weather Tool]
    H --> D
    F -->|No| I[Response]
    D --> I
    I --> B
```

## Project Structure

```text
simple_chatbot/
├── src/
│   └── simple_chatbot/
│       ├── api.py
│       ├── main.py
│       ├── ui.py
│       ├── graphs/
│       │   ├── nodes.py
│       │   ├── state.py
│       │   └── workflow.py
│       ├── llm/
│       │   └── llm_file.py
│       └── tools/
│           ├── math_tools.py
│           └── weather_tools.py
├── chatbot.ipynb
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
├── uv.lock
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd simple_chatbot
```

### 2. Install Dependencies

```bash
uv sync
```

### 3. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### 4. Run the Application

**Start the FastAPI backend:**

```bash
uv run uvicorn simple_chatbot.api:app --reload --app-dir src
```

**Start the Streamlit interface** in another terminal:

```bash
uv run streamlit run src/simple_chatbot/ui.py
```

**Run the CLI chatbot:**

```bash
uv run simple-chatbot
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/chat` | Send a message to the chatbot |

FastAPI interactive documentation:

```text
http://127.0.0.1:8000/docs
```

## Future Improvements

- Persistent conversation storage.
- Additional tools and API integrations.
- Improved error handling and validation.
- Enhanced frontend experience.
- Automated testing and deployment.

## Author

**Sujith Sourya Yedida**

Malaviya National Institute of Technology, Jaipur

CSE Dept

---

*Built to explore LLM applications, tool calling, and graph-based AI workflows.*
