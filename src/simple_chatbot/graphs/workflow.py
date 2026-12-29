
from langgraph.graph import START, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import MemorySaver

from simple_chatbot.graphs.state import State
from simple_chatbot.graphs.nodes import create_chatbot_node


def build_graph(llm, tools):

    # Bind tools to LLM
    llm_with_tools = llm.bind_tools(tools)

    # Create graph
    graph_builder = StateGraph(State)

    # Add chatbot node
    graph_builder.add_node(
        "CHATBOT",
        create_chatbot_node(llm_with_tools)
    )

    # Add tool node
    tool_node = ToolNode(tools=tools)

    graph_builder.add_node(
        "tools",
        tool_node
    )

    # Conditional routing
    graph_builder.add_conditional_edges(
        "CHATBOT",
        tools_condition
    )

    # Tool execution returns to chatbot
    graph_builder.add_edge("tools", "CHATBOT")

    # Starting edge
    graph_builder.add_edge(START, "CHATBOT")

    # Memory
    memory = MemorySaver()

    graph = graph_builder.compile(
        checkpointer=memory
    )

    return graph
