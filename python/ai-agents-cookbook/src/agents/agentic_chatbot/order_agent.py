from idlelib.debugobj_r import remote_object_tree_item

from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

from typing import TypedDict, Annotated
import operator

from langchain_core.messages import AnyMessage, SystemMessage, HumanMessage, ToolMessage


# An agent State has that keep state of the agent while it answers a query
class OrdersAgentState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]


# An agent class that manages all agentic interactions
class OrderAgent:
    # Setup the agent graph tools and memory

    def __init__(self, model, tools, system_prompt, debug):
        self.system_prompt = system_prompt
        self.debug = debug

        # Setup the graph for the agent manually

        agent_graph = StateGraph(OrdersAgentState)
        agent_graph.add_node("orders_llm", self.call_llm)
        agent_graph.add_node("orders_tools", self.call_tools)

        agent_graph.add_conditional_edges(
            "orders_llm", self.is_tool_call, {True: "orders_tools", False: END}
        )

        agent_graph.add_edge("orders_tools", "orders_llm")

        # SET where there graph starts
        agent_graph.set_entry_point("orders_llm")

        # Add chat memory
        self.memory = MemorySaver()

        # compile the graph
        self.agent_graph = agent_graph.compile(checkpointer=self.memory)

        # Setup tools
        self.tools = {tool.name: tool for tool in tools}
        if self.debug:
            print("\n Tools loaded: ", self.tools)

        # attack tools to model

        self.model = model.bind_tools(tools)

    # Call the LLm with the messages to get nex action/result
    def call_llm(self, state: OrdersAgentState):
        messages = state["messages"]

        # If system prompt exists, add to messages in the front
        if self.system_prompt:
            messages = [SystemMessage(content=self.system_prompt)] + messages

        # invoke the model with message history
        result = self.model.invoke(messages)
        if self.debug:
            print(f"\n LLM returned : {result}")

        # Return the LLm output
        return {"messages": [result]}

    # Check if the next action is a tool call
    def is_tool_call(self, state: OrdersAgentState):
        last_message = state["messages"][-1]

        # print("Last result from LLM: " last_message)

        # if tool action requested
        if len(last_message.tool_calls) > 0:
            return True
        else:
            return False

    # Execute the tool requested with the given parameters
    def call_tools(self, state: OrdersAgentState):
        tool_calls = state["messages"][-1].tool_calls
        results = []

        for tool in tool_calls:
            # Handle tool missing error
            if not tool["name"] in self.tools:
                print(f"\n Unknown tool: {tool['name']}")
                result = "Invalid tool found. Please retry"
            else:
                # Call the tool and colct result
                result = self.tools[tool["name"]].invoke(tool["args"])

            results.append(
                ToolMessage(
                    tool_call_id=tool["id"], name=tool["name"], content=str(result)
                )
            )

            if self.debug:
                print(f"\n Tool returned : {result}")
        return {"messages": results}
