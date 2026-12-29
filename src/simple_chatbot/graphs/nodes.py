
from simple_chatbot.graphs.state import State


def create_chatbot_node(llm_with_tools):

    def ChatBot(state: State) -> State:

        response = llm_with_tools.invoke(
            state["messages"]
        )

        return {
            "messages": [response]
        }

    return ChatBot
