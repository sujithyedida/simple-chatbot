
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

from fastapi import FastAPI
from pydantic import BaseModel, Field

from simple_chatbot.tools.math_tools import multiply_num
from simple_chatbot.tools.weather_tools import get_weather
from simple_chatbot.llm.llm_file import llm
from simple_chatbot.graphs.workflow import build_graph


# Initialize FastAPI
app = FastAPI(
    title="Simple Chatbot API",
    description="API for an AI-powered conversational chatbot.",
    version="1.0.0"
)


# Register tools
tools = [multiply_num, get_weather]


# Build LangGraph workflow
graph = build_graph(llm, tools)


# Request model
class ChatRequest(BaseModel):
    message: str = Field(min_length=1)
    thread_id: str = Field(min_length=1)


# Response model
class ChatResponse(BaseModel):
    response: str
    thread_id: str
    status: str


# Home endpoint
@app.get("/")
def home():
    return {"message": "Simple Chatbot API is running!"}


# Chat endpoint
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    config = {
        "configurable": {
            "thread_id": request.thread_id
        }
    }

    result = graph.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": request.message
                }
            ]
        },
        config
    )

    return ChatResponse(
        response=result["messages"][-1].content,
        thread_id=request.thread_id,
        status="success"
    )
