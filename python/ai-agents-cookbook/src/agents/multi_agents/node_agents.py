import functools

from langchain_core.messages import ToolMessage, AIMessage

from agents.product_qa_agentic.main import product_QnA_agent
from agents.agentic_chatbot.main import orders_agent

# Helper function to invoke an agent


def agent_node(state, agent, name, config):
    # Extract thread-id from request for conversation memory

    thread_id = config.get("configurable", {}).get("thread_id")

    # Set the config for calling the agent
    agent_config = {"configurable": {"thread_id": thread_id}}

    # Pass the thread-id to establish memory for chatbot
    # Invoke the agent with the state

    result = agent.invoke(state, agent_config)

    # Convert the agent output into a format that is suitable to append to the global state

    if isinstance(result, ToolMessage):
        pass
    else:
        last_message = result["messages"][-1]
        final_result = AIMessage(content=last_message.content)
        return {"messages": [final_result]}


# Create the product QnA node
product_QnA_node = functools.partial(
    agent_node, agent=product_QnA_agent, name="Product_QnA_Agent"
)

# Create the Orders node
# For a custom agent, the agent graph needs to be provided as input
orders_node = functools.partial(
    agent_node, agent=orders_agent.agent_graph, name="Orders_Agent"
)
