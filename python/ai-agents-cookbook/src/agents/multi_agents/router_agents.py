from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
from langchain_core.messages import AnyMessage, SystemMessage, HumanMessage, ToolMessage
from langgraph.graph.message import add_messages

from agents.agentic_chatbot.main import orders_agent
from agents.multi_agents.node_agents import product_QnA_node, orders_node


class RouterAgentState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]


class RouterAgent:
    def __init__(self, model, system_prompt, smalltalk_prompt, debug=False):
        self.model = model
        self.system_prompt = system_prompt
        self.smalltalk_prompt = smalltalk_prompt
        self.debug = debug

        router_graph = StateGraph(RouterAgentState)
        router_graph.add_node("Router", self.call_llm)
        router_graph.add_node("Product_Agent", product_QnA_node)
        router_graph.add_node("Orders_Agent", orders_node)
        router_graph.add_node("Small_Talk", self.respond_smalltalk)

        router_graph.add_conditional_edges(
            "Router",
            self.find_route,
            {
                "PRODUCT": "Product_Agent",
                "ORDER": "Orders_Agent",
                "SMALLTALK": "Small_Talk",
                "END": END,
            },
        )

        router_graph.add_edge("Product_Agent", END)
        router_graph.add_edge("Orders_Agent", END)
        router_graph.add_edge("Small_Talk", END)

        # Set where the graph starts

        router_graph.set_entry_point("Router")
        self.router_graph = router_graph.compile()

    def call_llm(self, state: RouterAgentState):
        messages = state["messages"]

        if self.debug:
            print(f"Call LLM received {messages}")

        # Add system prompt to messages
        messages_with_system = [SystemMessage(content=self.system_prompt)] + messages

        result = self.model.invoke(messages_with_system)

        if self.debug:
            print(f"Call LLM result: {result}")
        return {"messages": [result]}

    def respond_smalltalk(self, state: RouterAgentState):
        messages = state["messages"]

        if self.debug:
            print(f"SMALL TALK received {messages}")

        # If system prompt exists, add to messages at the front
        messages = [SystemMessage(content=self.smalltalk_prompt)] + messages

        # Invoke the model
        result = self.model.invoke(messages)

        if self.debug:
            print(f"SMALL TALK result: {result}")

        return {"messages": [result]}

    def find_route(self, state: RouterAgentState):
        last_message = state["messages"][-1]
        if self.debug:
            print("Router: Last result from LLM : ", last_message)

        # Set the last message as the destination
        destination = last_message.content

        if self.debug:
            print(f"Destination chosen: {destination}")
        return destination
