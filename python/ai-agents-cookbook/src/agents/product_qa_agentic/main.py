from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from agents.product_qa_agentic.add_product_description import get_product_features
from agents.product_qa_agentic.tools import get_laptop_price
from agents.base import model
import uuid

system_prompt = SystemMessage(
    """you are professional chatbot taht answers questions about laptops sold by your company.
    To answer questions abut laptops. you will ONLY use the available tols and NOT you own memory.
    
    You will handle small talk and greetings by producing professional responses.  
    """
)

tools = [get_laptop_price, get_product_features]

# Create the agent at module level so it can be imported
checkpointer = MemorySaver()

product_QnA_agent = create_react_agent(
    model=model,
    tools=tools,
    prompt=system_prompt,
    debug=False,
    checkpointer=checkpointer,
)

if __name__ == "__main__":
    config = {"configurable": {"thread_id": uuid.uuid4()}}

    # SAMPLES 1

    # inputs = {
    #    "messages": [
    #        HumanMessage("What are the features and pricing for GammaAir?")
    #    ]
    # }

    # for stream  in product_QnA_agent.stream(inputs, config, stream_mode="values"):
    #    message = stream["messages"][-1]
    #    if isinstance(message, tuple):
    #        print(message)
    #    else:
    #        message.pretty_print()

    # SAMPLE 2

    # user_input =[
    #     'Hello',
    #     "I am looking the buy laptop",
    #     "Tell me about a list of available laptop names",
    #     "How much does it cost?",
    #     "Give me similar information about OmegaPro",
    #     "What info do you have on AcmeRight ?",
    #     "Thanks for the help"
    # ]
    #
    # for input  in user_input:
    #     print(f"------------------\n User: {input}")
    #     user_message = {"messages": [HumanMessage(input)]}
    #     ai_response = product_QnA_agent.invoke(user_message, config=config)
    #     print(f"AGENT: {ai_response['messages'][-1].content}")

    # Example 3

    def execute_prompt(user, config, prompt):
        inputs = {"messages": [("user", prompt)]}
        print(f"------------------\n User {user}: {inputs}")
        ai_response = product_QnA_agent.invoke(inputs, config=config)
        print(f"\n{user}: {ai_response['messages'][-1].content}")

    config_1 = {"configurable": {"thread_id": uuid.uuid4()}}
    config_2 = {"configurable": {"thread_id": uuid.uuid4()}}

    execute_prompt("USER 1", config_1, "Tell me about the features of SpectraBook")
    execute_prompt("USER 2", config_2, "Tell me about the features of GammaAir")
    execute_prompt("USER 1", config_1, "What is the price ?")
    execute_prompt("USER 2", config_2, "What is the price ?")
