from IPython.display import Image
import os
import uuid
from agents.base import model
from agents.summarizer_chatbot.summary_agent import SummaryAgent
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

if __name__ == "__main__":
    summarizer_prompt = """
    You are a document summarizer who can summarize a document provided to you.
    For the input provided, create a summary with less than 50 words.
    If the user has provided critique, respond with a revised version of your previous attempts  
    """

    reviewer_prompt = """
    You are a reviewer grading summaries for an article.
    Compare the user input document and generated summary.
    
    Check if the summary accurately reflects the contents of the document.
    Provide recommendations for improvement in less than 50 words. 
    """

    summary_chatbot = SummaryAgent(
        model=model,
        summarizer_prompt=summarizer_prompt,
        reviewer_prompt=reviewer_prompt,
        debug=True,
    )

    Image(summary_chatbot.summary_agent_graph.get_graph().draw_mermaid_png())

    # Get the path relative to the agents directory
    current_dir = os.path.dirname(os.path.abspath(__file__))
    pdf_path = os.path.join(
        current_dir, "..", "data", "EcoSprint_Specification_Document.pdf"
    )

    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    ### First Sample

    # #Pick the first page of the doc as content
    source_content = docs[0].page_content.replace("\n", " ")
    # print(f"Input :======== \n {source_content}\n")
    #
    # #Execute a single request with ebug On
    # config = {"configurable": {"thread_id": str(uuid.uuid4())}}
    #
    # messages = [HumanMessage(content=source_content)]
    # result = summary_chatbot.summary_agent_graph.invoke({"messages": messages}, config)
    #

    #### Second example

    user_inputs = [
        source_content,
        "Can you write the review by focusing more on the specifications?",
        "Can you remove details about the touchscreen?",
    ]

    config = {"configurable": {"thread_id": "thread-summarizer"}}

    for input in user_inputs:
        print(f"------------------------- \n User: {input}")
        # Format the user message

        user_message = {"messages": [HumanMessage(input)]}

        # Get response from agent

        ai_response = summary_chatbot.summary_agent_graph.invoke(
            user_message, config=config
        )

        print(f"\n AGENT : {ai_response['messages'][-1].content}")
