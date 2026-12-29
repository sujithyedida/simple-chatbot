
from langchain_groq import ChatGroq


llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    max_tokens=200,
    temperature=0
)
