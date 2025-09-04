from IPython.display import Image
from agents.base import model
from agents.multi_agents.router_agents import RouterAgent

from langchain_core.messages import HumanMessage
import uuid

system_prompt = """
You are a Router, that analyzer the input query and choose 4 options:
SMALLTALK: If the user input small talk, like greetings and good byes.
PRODUCT: if the query is a product question about laptops, like features, specifications and pricing.
ORDER: if the query is about orders for laptops, like order status, order details or update oder quantity
END: default, when its neither PRODUCT or ORDER.

The output should only be just one word out of the possible 4 : SMALLTALK, PRODUCT, ORDER, END. 
"""


smalltalk_prompt = """
if the user request is small talk, like greetings adn goodbyes, respond professionally.
Mention that you will be able to answer questions about laptops product features and provide order status and updates. 
"""

if __name__ == "__main__":
    router_agent = RouterAgent(
        model,
        system_prompt=system_prompt,
        smalltalk_prompt=smalltalk_prompt,
        debug=False,
    )
    Image(router_agent.router_graph.get_graph().draw_mermaid_png())

    # messages = [HumanMessage(content="Tell me about the features of SpectraBook")]
    #
    # config = {"configurable": {"thread_id": uuid.uuid4()}}
    #
    # result = router_agent.router_graph.invoke({"messages": messages},config=config)
    #
    # for messages in result['messages']:
    #
    #     print(messages.pretty_repr())

    # messages = [HumanMessage(content="What is the status of the order ORD-7311?")]
    #
    # config = {"configurable": {"thread_id": uuid.uuid4()}}
    #
    # result = router_agent.router_graph.invoke({"messages": messages}, config=config)
    #
    # for messages in result['messages']:
    #     print(messages.pretty_repr())

    user_inputs = [
        "How are you doing?Please show me the details of the order ORD-7311",
        "Can you add one more of that laptop to the order?",
        "Tell me about the features of SpectraBook laptop",
        "How much does it cost?",
        "Bye",
    ]

    config = {"configurable": {"thread_id": uuid.uuid4()}}

    for input in user_inputs:
        print(f"------------ \nUUSER : {input}")

        # Format the user message
        user_message = {"messages": [HumanMessage(input)]}

        ai_response = router_agent.router_graph.invoke(user_message, config=config)

        print(f"\nAGENT : {ai_response['messages'][-1].content}")
