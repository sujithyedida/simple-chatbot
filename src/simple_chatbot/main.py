
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

from simple_chatbot.tools.math_tools import multiply_num
from simple_chatbot.tools.weather_tools import get_weather
from simple_chatbot.llm.llm_file import llm
from simple_chatbot.graphs.workflow import build_graph


def main():

    # Register tools
    tools = [
        multiply_num,
        get_weather
    ]

    # Build graph
    graph = build_graph(llm, tools)

    # Configuration for conversation memory
    config = {
        "configurable": {
            "thread_id": "thread1"
        }
    }

    # Chat loop
    while True:

        x = input("\nEnter question: ").strip()

        if x.lower() == "exit":
            print("Exiting Simple Chatbot...")
            break

        if not x:
            continue

        result = graph.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": x
                    }
                ]
            },
            config=config
        )

        result["messages"][-1].pretty_print()


if __name__ == "__main__":
    main()
