from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

from typing import TypedDict, Annotated
import operator
from langchain_core.messages import AnyMessage, SystemMessage, HumanMessage, ToolMessage


class SummaryAgentState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]


class SummaryAgent:
    def __init__(self, model, summarizer_prompt, reviewer_prompt, debug=False):
        self.model = model
        self.summarizer_prompt = summarizer_prompt
        self.reviewer_prompt = reviewer_prompt
        self.debug = debug

        summary_agent_graph = StateGraph(SummaryAgentState)
        summary_agent_graph.add_node("summarizer", self.generate_summary)
        summary_agent_graph.add_node("reviewer", self.review_summary)

        summary_agent_graph.add_conditional_edges(
            "summarizer", self.should_continue, {True: "reviewer", False: END}
        )

        summary_agent_graph.add_edge("reviewer", "summarizer")
        summary_agent_graph.set_entry_point("summarizer")

        # Add chat memory
        self.memory = MemorySaver()
        # Compile the graph
        self.summary_agent_graph = summary_agent_graph.compile(checkpointer=self.memory)

    def generate_summary(self, state: SummaryAgentState):
        messages = state["messages"]

        # prepend the summarizer with the message history
        messages = [SystemMessage(content=self.summarizer_prompt)] + messages

        result = self.model.invoke(messages)

        if self.debug:
            print(f"========\n Generator returned output: {result.content}")
        return {"messages": [result]}

    def review_summary(self, state: SummaryAgentState):
        messages = state["messages"]

        # Prepend Reviewer system prompt to messages
        messages = [SystemMessage(content=self.reviewer_prompt)] + messages

        # invoke the reviewer with message history
        result = self.model.invoke(messages)

        if self.debug:
            print(f"**********\n Reviewer returned output: {result.content}")
        return {"messages": [result]}

    def should_continue(self, state: SummaryAgentState):
        total_reviews = len(state["messages"]) / 2

        if self.debug:
            print(f"Iteration number: {total_reviews}")

        if len(state["messages"]) > 4:
            return False
        else:
            return True
