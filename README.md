 <p align="center">
  <img src="assets/simple-chatbot-banner.png" alt="Simple Chatbot Banner" width="100%">
</p>

<h1 align="center">Simple Chatbot</h1>

<p align="center">
  An AI-powered conversational chatbot built with LangGraph, LangChain, Groq, FastAPI, and Streamlit.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain">
  <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangGraph">
  <img src="https://img.shields.io/badge/Groq-F55036?style=for-the-badge&logo=groq&logoColor=white" alt="Groq">
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
</p>

---

## Overview

Simple Chatbot is an AI-powered conversational application designed to explore LLM integration, tool calling, and graph-based workflow orchestration.

Built using LangGraph and LangChain, the application uses a Qwen language model hosted through Groq to process natural-language queries and execute tools when required.

The application provides three interfaces:

- **Streamlit:** Interactive web-based chat interface.
- **FastAPI:** REST API for chatbot interactions.
- **CLI:** Terminal-based chatbot interface.

## Features

- **Conversational AI:** Uses a Qwen model hosted through Groq for natural-language conversations.
- **Tool Integration:** Dynamically invokes tools based on user queries.
- **Mathematical Operations:** Performs multiplication through a custom LangChain tool.
- **Weather Information:** Retrieves current weather information using the Open-Meteo API.
- **Conversation Memory:** Maintains conversation context using LangGraph's in-memory checkpointing.
- **Graph-Based Workflow:** Uses LangGraph for chatbot execution and conditional tool routing.
- **REST API:** Exposes chatbot functionality through FastAPI.
- **Interactive Interface:** Provides a web-based chat experience using Streamlit.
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

The application uses LangGraph to coordinate conversations, invoke tools when necessary, and manage conversation state.

```mermaid
flowchart TD
    A[User] --> B[Streamlit UI]
    B --> C[FastAPI Backend]
    C --> D[LangGraph Workflow]

    E[User] --> F[CLI]
    F --> D

    D --> G[Qwen via Groq]
    G --> H{Tool Required?}

    H -->|Yes| I[Tool Node]
    I --> J[Math Tool / Weather Tool]
    J --> D

    H -->|No| K[Response]
    D --> K

    K --> B
    K --> F
```

## Project Structure

```text
simple-chatbot/
│
├── assets/
│   └── simple-chatbot-banner.png
│
├── src/
│   └── simple_chatbot/
│       ├── __init__.py
│       ├── api.py
│       ├── main.py
│       ├── ui.py
│       │
│       ├── graphs/
│       │   ├── __init__.py
│       │   ├── nodes.py
│       │   ├── state.py
│       │   └── workflow.py
│       │
│       ├── llm/
│       │   ├── __init__.py
│       │   └── llm_file.py
│       │
│       └── tools/
│           ├── __init__.py
│           ├── math_tools.py
│           └── weather_tools.py
│
├── chatbot.ipynb
├── .env.example
├── .gitignore
├── .python-version
├── pyproject.toml
├── requirements.txt
├── uv.lock
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sujithyedida/simple-chatbot.git

cd simple-chatbot
```

### 2. Install Dependencies

This project uses [uv](https://docs.astral.sh/uv/) for Python dependency management.

```bash
uv sync
```

### 3. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

You can obtain an API key from [Groq Console](https://console.groq.com/).

**Important:** Never commit your `.env` file or expose your API key publicly.

### 4. Run the Application

The application supports three execution interfaces.

**Option A: FastAPI Backend**

Start the backend server:

```bash
uv run uvicorn simple_chatbot.api:app --reload --app-dir src
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

**Option B: Streamlit Interface**

Open another terminal and run:

```bash
uv run streamlit run src/simple_chatbot/ui.py
```

The Streamlit interface will be available in your browser.

**Option C: Command-Line Interface**

Run the chatbot directly from the terminal:

```bash
uv run simple-chatbot
```

Type `exit` to terminate the conversation.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/chat` | Send a message to the chatbot |

### Chat Request Example

```json
{
  "message": "What is 25 multiplied by 4?",
  "thread_id": "thread1"
}
```

### Chat Response Example

```json
{
  "response": "25 multiplied by 4 is 100.",
  "thread_id": "thread1",
  "status": "success"
}
```

## Future Improvements

- Persistent conversation storage using a database.
- Additional tools and external API integrations.
- Improved frontend experience and chat history management.
- Automated testing and deployment.
- Enhanced observability and logging.

## Author

**Sujith Sourya Yedida**

Department of Computer Science and Engineering  
Malaviya National Institute of Technology, Jaipur

---

<p align="center">
  Built to explore LLM applications, tool calling, and graph-based AI workflows.
</p>