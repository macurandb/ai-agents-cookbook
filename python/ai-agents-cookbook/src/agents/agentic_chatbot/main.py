import uuid

from agents.agentic_chatbot.tools import get_orders_details, update_quantity
from agents.base import model
from agents.agentic_chatbot.order_agent import OrderAgent
from langchain_core.messages import SystemMessage, HumanMessage
from IPython.display import Image

system_prompt = """
   You are professional chatbot that manages orders for laptops sold by our company.
   The tools allow for retrieving order details as well as update order quantity.

   Do NOT reveal information about other orders that the one requested 
   You will handle small talk and greetings by producing professional responses.  
   """

orders_agent = OrderAgent(
    model, [get_orders_details, update_quantity], system_prompt, debug=False
)

if __name__ == "__main__":
    # Image(orders_agent.agent_graph.get_graph().draw_mermaid_png())

    user_inputs = [
        "How are you doing?",
        "Please show me the details odf the orders ORD-7311",
        "Can you add one more of that laptop to the order",
        "Can you show me the details",
        "Bye",
    ]

    config = {"configurable": {"thread_id": str(uuid.uuid4())}}

    for input in user_inputs:
        print(f"-------------------\nUSER: {input}")
        # Format the user message
        user_message = {"messages": [HumanMessage(input)]}

        ai_response = orders_agent.agent_graph.invoke(user_message, config=config)

        print(f"\nAGENT: {ai_response['messages'][-1].content}")
