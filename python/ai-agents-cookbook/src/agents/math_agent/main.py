from langchain_openai.llms import OpenAI
from langchain_openai.chat_models import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from langgraph.prebuilt import create_react_agent
from agents.math_agent.tools import find_sum, find_subtract, find_product, find_divide
from agents.base import model
# model = OpenAI(model="gpt-4o-mini", api_key=OPENAI_API_KEY)
# prompt = "the sky is"
# completion = model.invoke(prompt)
# print(completion)


if __name__ == "__main__":
    agents_tools = [find_sum, find_product, find_subtract, find_divide]

    system_prompt = SystemMessage(
        """
        You are a Math genius who can solve math problems. Solve the problems provided by the use,
        by using only tools available.
        Do not solve the problem  yourself.
        """
    )

    agent_graph = create_react_agent(
        model=model, prompt=system_prompt, tools=agents_tools, debug=False
    )

    inputs = {"messages": [("user", "what is the sum of 2 and 3 ?")]}
    result = agent_graph.invoke(inputs)
    print(result)

    print(f"Agent returned: {result['messages'][-1].content}\n")
    print("Step by Step execution")
    for message in result["messages"]:
        print(message.pretty_repr())

    inputs = {"messages": [("user", "what is the product of 5 and 3 ?")]}
    result = agent_graph.invoke(inputs)
    print(result)

    print(f"Agent returned: {result['messages'][-1].content}\n")
    print("Step by Step execution")
    for message in result["messages"]:
        print(message.pretty_repr())

    inputs = {"messages": [("user", "what is the subtract of 5 and 3 ?")]}
    result = agent_graph.invoke(inputs)
    print(result)

    print(f"Agent returned: {result['messages'][-1].content}\n")
    print("Step by Step execution")
    for message in result["messages"]:
        print(message.pretty_repr())
    #
    # from langchain_core.messages import HumanMessage
    # model = ChatOpenAI(api_key=OPENAI_API_KEY)
    # system_msg = SystemMessage('You are a helpful assistant ')
    # prompt = [system_msg, HumanMessage('What is the capital of France?')]
    # completion = model.invoke(prompt)
    # print(completion)
